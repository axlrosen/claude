#!/usr/bin/env python3
"""Newsletter adaptor.

Polls newsletter RSS feeds, rewrites each new post with Claude according to a
prompt file you control, then emails the result and writes a web copy.

Links and images survive the rewrite because the model never sees real URLs:
each link becomes a short token (L1, L2, ...) and each image becomes a
placeholder ([[IMG1]], ...). After the rewrite the tokens are swapped back.

Usage:
    python adaptor.py                 # process new posts from every feed
    python adaptor.py --dry-run       # rewrite, but don't email or save state
    python adaptor.py --url URL       # (re)process one specific post
    python adaptor.py --latest        # (re)process the newest post of each feed
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import html
import json
import os
import re
import smtplib
import sys
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from email.message import EmailMessage
from pathlib import Path

import feedparser
import markdown as md
from bs4 import BeautifulSoup, Tag
from markdownify import markdownify

HERE = Path(__file__).resolve().parent
CONFIG_PATH = HERE / "config.json"
STATE_PATH = HERE / "state.json"
SITE_DIR = HERE / "site"
PREVIEW_DIR = SITE_DIR / "previews"  # dry runs land here, so they show up on the web copy too

USER_AGENT = "newsletter-adaptor/1.0 (+https://github.com/axlrosen/claude)"

# ---------------------------------------------------------------------------
# Config and state
# ---------------------------------------------------------------------------


def load_json(path: Path, default):
    if path.exists():
        return json.loads(path.read_text())
    return default


def save_json(path: Path, data) -> None:
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


# ---------------------------------------------------------------------------
# Feed fetching
# ---------------------------------------------------------------------------


@dataclass
class Post:
    feed_name: str
    guid: str
    title: str
    link: str
    published: str
    html: str
    published_at: dt.datetime | None = None


def _download(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read()


def fetch_feed(feed_cfg: dict) -> list[Post]:
    """Fetch the first of the feed's URLs that works: url, then any fallback_urls
    (other official copies of the same newsletter, such as an author's mirror)."""
    urls = [feed_cfg["url"], *feed_cfg.get("fallback_urls", [])]
    errors = []
    for url in urls:
        try:
            parsed = feedparser.parse(_download(url))
        except Exception as e:  # noqa: BLE001
            errors.append(f"{url}: {e}")
            continue
        if not parsed.entries:
            errors.append(f"{url}: no entries")
            continue
        if url != urls[0]:
            print(f"  ({'; '.join(errors)}) using {url}", flush=True)
        return _posts_from(parsed, feed_cfg.get("name") or parsed.feed.get("title", url))
    raise RuntimeError(" | ".join(errors))


def _posts_from(parsed, feed_name: str) -> list[Post]:
    posts = []
    for e in parsed.entries:
        body = ""
        if e.get("content"):
            body = max((c.value for c in e.content), key=len)
        elif e.get("summary"):
            body = e.summary
        posts.append(
            Post(
                feed_name=feed_name,
                guid=e.get("id") or e.get("link"),
                title=html.unescape(e.get("title", "(untitled)")),
                link=e.get("link", ""),
                published=e.get("published", ""),
                published_at=dt.datetime(*e.published_parsed[:6], tzinfo=dt.timezone.utc) if e.get("published_parsed") else None,
                html=body,
            )
        )
    return posts


def post_key(post: Post) -> str:
    """Identity of a post that stays the same across copies of a feed."""
    return re.sub(r"[^a-z0-9]+", " ", post.title.lower()).strip()


# ---------------------------------------------------------------------------
# HTML -> tokenized Markdown
# ---------------------------------------------------------------------------


@dataclass
class Assets:
    links: dict[str, str] = field(default_factory=dict)  # "L1" -> url
    images: dict[str, dict] = field(default_factory=dict)  # "IMG1" -> {src, alt, caption, href}

    def add_link(self, url: str) -> str:
        key = f"L{len(self.links) + 1}"
        self.links[key] = url
        return key

    def add_image(self, src: str, alt: str = "", caption: str = "", href: str = "") -> str:
        key = f"IMG{len(self.images) + 1}"
        self.images[key] = {"src": src, "alt": alt, "caption": caption, "href": href}
        return key


JUNK_SELECTORS = [
    ".subscription-widget-wrap",
    ".subscription-widget-wrap-editor",
    ".subscribe-widget",
    "p.button-wrapper",
    ".button-wrapper",
    ".share-dialog",
    "script",
    "style",
    "form",
]


def _best_img_src(img: Tag) -> str:
    src = img.get("src") or ""
    if not src and img.get("srcset"):
        src = img["srcset"].split(",")[-1].strip().split(" ")[0]
    return src


def tokenize_html(body_html: str) -> tuple[str, Assets]:
    """Turn post HTML into Markdown with link/image placeholders."""
    soup = BeautifulSoup(body_html, "lxml")
    assets = Assets()

    for sel in JUNK_SELECTORS:
        for node in soup.select(sel):
            node.decompose()

    # Substack embeds (tweets etc.) carry their content in a data-attrs JSON blob.
    for node in soup.select("[data-attrs]"):
        if not node.parent:
            continue
        try:
            attrs = json.loads(node["data-attrs"])
        except (ValueError, TypeError):
            continue
        if not isinstance(attrs, dict):
            continue
        text = attrs.get("full_text") or attrs.get("text")
        url = attrs.get("url")
        if not (text and url):
            continue
        who = attrs.get("name") or attrs.get("username") or "Embedded post"
        quote = soup.new_tag("blockquote")
        p = soup.new_tag("p")
        a = soup.new_tag("a", href=url)
        a.string = who
        p.append(a)
        p.append(": " + text)
        quote.append(p)
        node.replace_with(quote)

    # Figures (Substack wraps every image in one) -> single placeholder paragraph.
    for fig in soup.find_all("figure"):
        img = fig.find("img")
        if not img:
            continue
        cap_node = fig.find("figcaption")
        caption = cap_node.get_text(" ", strip=True) if cap_node else ""
        link = fig.find("a", href=True)
        key = assets.add_image(_best_img_src(img), img.get("alt", ""), caption, link["href"] if link else "")
        p = soup.new_tag("p")
        p.string = f"[[{key}]]"
        container = fig
        if fig.parent and "captioned-image-container" in (fig.parent.get("class") or []):
            container = fig.parent
        container.replace_with(p)

    for img in soup.find_all("img"):
        src = _best_img_src(img)
        if not src:
            img.decompose()
            continue
        key = assets.add_image(src, img.get("alt", ""))
        img.replace_with(f"[[{key}]]")

    for a in soup.find_all("a", href=True):
        href = a["href"].strip()
        if href.startswith("#") or href.startswith("mailto:") or not href:
            continue
        a["href"] = assets.add_link(href)
        for attr in ("title", "rel", "target", "class"):
            a.attrs.pop(attr, None)

    root = soup.body or soup
    text = markdownify(str(root), heading_style="ATX", bullets="-", strip=["span", "div"])
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    return text, assets


# ---------------------------------------------------------------------------
# Chunking
# ---------------------------------------------------------------------------

HEADING_RE = re.compile(r"^#{1,6} ", re.M)


def split_sections(text: str) -> list[str]:
    starts = [m.start() for m in HEADING_RE.finditer(text)]
    if not starts or starts[0] != 0:
        starts = [0] + starts
    starts.append(len(text))
    return [text[a:b].strip() for a, b in zip(starts, starts[1:]) if text[a:b].strip()]


def chunk_sections(sections: list[str], max_chars: int) -> list[str]:
    chunks: list[str] = []
    cur = ""
    for s in sections:
        if cur and len(cur) + len(s) > max_chars:
            chunks.append(cur)
            cur = ""
        cur = f"{cur}\n\n{s}" if cur else s
    if cur:
        chunks.append(cur)
    return chunks


def outline(text: str) -> str:
    return "\n".join(line for line in text.splitlines() if HEADING_RE.match(line))


# ---------------------------------------------------------------------------
# Rewriting with Claude
# ---------------------------------------------------------------------------

SYSTEM_PROMPT = """\
You adapt newsletter posts for one reader, following that reader's instructions.

The post is given as Markdown in which every URL has been replaced by a token:
- Links look like [text](L12). Keep the exact token (L12) for any link you keep.
  You may reword the link text. Never invent a token that isn't in the input.
- Images appear on their own line as [[IMG3]]. To keep an image, put its
  placeholder on its own line exactly as given. Leave it out to drop the image.

Output only the adapted post as Markdown: no preamble, no remarks about what
you changed, no code fences around the whole thing. Use ## and ### headings.
Do not make up facts, quotes or links that are not in the source.
"""


def build_user_message(reader_prompt: str, post: Post, chunk: str, idx: int, total: int, full_outline: str) -> str:
    parts = [
        "<reader_instructions>\n" + reader_prompt.strip() + "\n</reader_instructions>",
        f"<post_title>{post.title}</post_title>",
    ]
    if total > 1:
        parts.append(
            f"This post is long, so it is being adapted in {total} parts. This is part {idx} of {total}. "
            "Adapt only the text in this part. "
            + ("Write any opening summary the instructions ask for at the start of this part. " if idx == 1 else
               "Do not write an introduction or an overall summary; continue as if mid-document. ")
            + ("" if idx == total else
               "Do not write any closing sections the instructions ask for (they come at the end of the last part). ")
            + "Here is the outline of the whole post for context:\n<outline>\n" + full_outline + "\n</outline>"
        )
    parts.append("<post>\n" + chunk + "\n</post>")
    return "\n\n".join(parts)


def rewrite_chunk(client, cfg: dict, reader_prompt: str, post: Post, chunk: str, idx: int, total: int, full_outline: str) -> str:
    with client.beta.messages.stream(
        model=cfg["model"],
        max_tokens=64000,
        system=SYSTEM_PROMPT,
        thinking={"type": "adaptive"},
        output_config={"effort": cfg.get("effort", "medium")},
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        messages=[{"role": "user", "content": build_user_message(reader_prompt, post, chunk, idx, total, full_outline)}],
    ) as stream:
        msg = stream.get_final_message()
    if msg.stop_reason == "refusal":
        raise RuntimeError(f"Model declined part {idx} of '{post.title}'")
    out = "".join(b.text for b in msg.content if b.type == "text").strip()
    if msg.stop_reason == "max_tokens":
        out += "\n\n*(This part was cut off at the length limit.)*"
    u = msg.usage
    print(f"  part {idx}/{total}: {u.input_tokens} in, {u.output_tokens} out ({msg.model})", flush=True)
    return out, {"model": msg.model, "input_tokens": u.input_tokens, "output_tokens": u.output_tokens}


# US$ per million tokens (Anthropic list prices). Thinking tokens count as output.
# config.json "prices" can override or add models.
PRICES = {
    "claude-opus-5-5": {"input": 4.00, "output": 20.00},
    "claude-sonnet-5-5": {"input": 2.00, "output": 10.00},
    "claude-haiku-5-5": {"input": 0.10, "output": 0.50},
    "claude-opus-4-8": {"input": 5.00, "output": 25.00},
}


def cost_of(usages: list[dict], cfg: dict) -> dict:
    prices = {**PRICES, **cfg.get("prices", {})}
    total = {"input_tokens": 0, "output_tokens": 0, "usd": 0.0}
    for u in usages:
        p = prices.get(u["model"]) or prices.get(cfg["model"]) or {"input": 0, "output": 0}
        total["input_tokens"] += u["input_tokens"]
        total["output_tokens"] += u["output_tokens"]
        total["usd"] += (u["input_tokens"] * p["input"] + u["output_tokens"] * p["output"]) / 1e6
    total["usd"] = round(total["usd"], 4)
    return total


def rewrite_post(client, cfg: dict, reader_prompt: str, post: Post, text: str) -> tuple[str, dict]:
    chunks = chunk_sections(split_sections(text), cfg.get("chunk_chars", 60000))
    full_outline = outline(text)
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        futures = [
            pool.submit(rewrite_chunk, client, cfg, reader_prompt, post, c, i + 1, len(chunks), full_outline)
            for i, c in enumerate(chunks)
        ]
        results = [f.result() for f in futures]
    cost = cost_of([u for _, u in results], cfg)
    print(f"  cost: ${cost['usd']:.2f} ({cost['input_tokens']:,} input + {cost['output_tokens']:,} output tokens)", flush=True)
    if os.environ.get("GITHUB_ACTIONS"):
        print(f"::notice::{post.title}: ${cost['usd']:.2f} ({cost['input_tokens']:,} in, {cost['output_tokens']:,} out)", flush=True)
    return "\n\n".join(t for t, _ in results), cost


# ---------------------------------------------------------------------------
# Tokenized Markdown -> HTML
# ---------------------------------------------------------------------------


def image_html(img: dict) -> str:
    src = html.escape(img["src"], quote=True)
    alt = html.escape(img.get("alt") or "", quote=True)
    tag = f'<img src="{src}" alt="{alt}" style="max-width:100%;height:auto;display:block;margin:0 auto;">'
    if img.get("href"):
        tag = f'<a href="{html.escape(img["href"], quote=True)}">{tag}</a>'
    cap = img.get("caption")
    cap_html = f'<figcaption style="font-size:14px;color:#757575;text-align:center;margin-top:8px;">{html.escape(cap)}</figcaption>' if cap else ""
    return f'<figure style="margin:28px 0;">{tag}{cap_html}</figure>'


def _match_anchor(slug: str, anchors: set[str]) -> str | None:
    """Find our heading for an original section slug, allowing for a lightly renamed heading
    (same first two words, e.g. open-weights-are-unsafe... -> open-weights-and-cryptography)."""
    if slug in anchors:
        return slug
    head = "-".join(slug.split("-")[:2])
    close = [a for a in anchors if "-" in head and a.startswith(head + "-") or a == head]
    return close[0] if len(close) == 1 else None


def md_to_html(markdown_text: str, assets: Assets) -> str:
    """Markdown with link/image tokens -> HTML with the real URLs."""
    body = md.markdown(markdown_text, extensions=["extra", "sane_lists"])

    def img_sub(m):
        img = assets.images.get(m.group(1))
        return image_html(img) if img else ""

    body = re.sub(r"<p>\s*\[\[(IMG\d+)\]\]\s*</p>", img_sub, body)
    body = re.sub(r"\[\[(IMG\d+)\]\]", img_sub, body)
    soup = BeautifulSoup(body, "lxml")
    for a in soup.find_all("a", href=True):
        if re.fullmatch(r"L\d+", a["href"]):
            url = assets.links.get(a["href"])
            if url:
                a["href"] = url
            else:
                a.unwrap()  # model invented a token: keep the text, drop the link
    root = soup.body
    return "".join(str(c) for c in root.contents) if root else ""


def link_sections(body_html: str) -> str:
    """Give headings anchors and point table-of-contents links at them."""
    soup = BeautifulSoup(body_html, "lxml")
    anchors = set()
    for h in soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6"]):
        hid = slugify(h.get_text(" ", strip=True))
        h["id"] = hid
        h.insert(0, soup.new_tag("a", attrs={"name": hid}))  # some email clients only honor name=
        anchors.add(hid)
    for a in soup.find_all("a", href=True):
        url = a["href"]
        # Section links (Substack: /i/<post id>/<section>, or a #fragment) go to our own heading
        # when that section survived; otherwise they keep pointing at the original.
        m = re.search(r"/i/\d+/([a-z0-9-]+)/?$", url) or re.match(r"#([a-z0-9-]+)$", url)
        target = _match_anchor(m.group(1), anchors) if m else None
        if target:
            a["href"] = f"#{target}"
    root = soup.body
    return "".join(str(c) for c in root.contents) if root else ""


def detokenize(markdown_text: str, assets: Assets) -> str:
    return link_sections(md_to_html(markdown_text, assets))


# ---------------------------------------------------------------------------
# Item mode: split into topics, keep/skip each, rewrite kept ones, link originals
# ---------------------------------------------------------------------------

ITEMS_SYSTEM_PROMPT = """\
You adapt newsletter posts for one reader, following that reader's instructions.

The post is given as numbered blocks, [B1], [B2], ... in order. Some blocks are
section headings (they start with #). In the text, every URL has been replaced by a
token: links look like [text](L12) and images are placeholders like [[IMG3]].

Divide the post into items. An item is one topic or story: for example one piece of
news together with the quotes and commentary about it, or one argument and its
discussion. An item is usually several blocks; a section may hold one item or many.
Don't split one story into several items, and don't merge unrelated stories. Items
never include heading blocks and never cross a section heading. Cover every
non-heading block exactly once, in order.

For each item give:
- title: a short plain label for the topic (a few words).
- first, last: the numbers of its first and last block.
- keep: whether the reader wants it, following their instructions.
- reason: at most 12 words on why it is kept or skipped.
- text: for kept items, the item as the reader should read it, following their
  instructions on tone and length, as Markdown without headings. Keep link tokens
  exactly as given (L12) for links you keep and never invent one; keep an image by
  putting its placeholder on its own line. For skipped items, an empty string.
"""

ITEMS_SCHEMA = {
    "type": "object",
    "properties": {
        "items": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "title": {"type": "string"},
                    "first": {"type": "integer"},
                    "last": {"type": "integer"},
                    "keep": {"type": "boolean"},
                    "reason": {"type": "string"},
                    "text": {"type": "string"},
                },
                "required": ["title", "first", "last", "keep", "reason", "text"],
                "additionalProperties": False,
            },
        }
    },
    "required": ["items"],
    "additionalProperties": False,
}


def split_blocks(text: str) -> list[str]:
    return [b.strip() for b in re.split(r"\n\s*\n", text) if b.strip()]


def is_heading(block: str) -> bool:
    return bool(HEADING_RE.match(block))


def plain_text(block: str) -> str:
    t = re.sub(r"\[\[IMG\d+\]\]", " ", block)
    t = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"[*_>#`]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def text_fragment_link(url: str, block: str) -> str:
    """Link that opens the original and scrolls to (and highlights) this block's opening words."""
    words = plain_text(block).split()[:8]
    if not words:
        return url
    frag = urllib.parse.quote(" ".join(words), safe="").replace("-", "%2D")
    return f"{url.split('#')[0]}#:~:text={frag}"


def adapt_items(client, cfg: dict, reader_prompt: str, post: Post, text: str, assets: Assets):
    blocks = split_blocks(text)
    numbered = "\n\n".join(f"[B{i + 1}] {b}" for i, b in enumerate(blocks))
    user = (
        "<reader_instructions>\n" + reader_prompt + "\n</reader_instructions>\n\n"
        f"<post_title>{post.title}</post_title>\n\n<post>\n{numbered}\n</post>"
    )
    with client.beta.messages.stream(
        model=cfg["model"],
        max_tokens=128000,
        system=ITEMS_SYSTEM_PROMPT,
        thinking={"type": "adaptive"},
        output_config={"effort": cfg.get("effort", "medium"), "format": {"type": "json_schema", "schema": ITEMS_SCHEMA}},
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        messages=[{"role": "user", "content": user}],
    ) as stream:
        msg = stream.get_final_message()
    if msg.stop_reason == "refusal":
        raise RuntimeError(f"Model declined '{post.title}'")
    if msg.stop_reason == "max_tokens":
        raise RuntimeError(f"Output for '{post.title}' hit the length limit")
    raw = next(b.text for b in msg.content if b.type == "text")
    items = json.loads(raw)["items"]
    usage = {"model": msg.model, "input_tokens": msg.usage.input_tokens, "output_tokens": msg.usage.output_tokens}
    cost = cost_of([usage], cfg)
    kept = sum(1 for it in items if it["keep"])
    print(f"  {len(blocks)} blocks -> {len(items)} items, {kept} kept; cost ${cost['usd']:.2f} "
          f"({usage['input_tokens']:,} in, {usage['output_tokens']:,} out)", flush=True)
    if os.environ.get("GITHUB_ACTIONS"):
        print(f"::notice::{post.title}: {kept}/{len(items)} items kept, ${cost['usd']:.2f}", flush=True)
    return render_items(post, blocks, items, assets) + (cost,)


def render_items(post: Post, blocks: list[str], items: list[dict], assets: Assets):
    """Returns (web_html, email_html, plain_markdown)."""
    n = len(blocks)

    def section_of(i: int) -> int | None:  # index of the heading block above block i (0-based)
        for j in range(i, -1, -1):
            if is_heading(blocks[j]):
                return j
        return None

    def original_blocks(it) -> list[str]:
        a, b = max(1, it["first"]), min(n, it["last"])
        return [blocks[i] for i in range(a - 1, b) if not is_heading(blocks[i])]

    web, email, plain = [], [], []
    current = "start"
    for it in sorted(items, key=lambda x: x["first"]):
        if not it["keep"] or not it["text"].strip():
            continue
        orig = original_blocks(it)
        sec = section_of(max(0, min(n, it["first"]) - 1))
        if sec != current:
            current = sec
            if sec is not None:
                h = md_to_html(blocks[sec], assets)
                web.append(h); email.append(h); plain.append(blocks[sec])
        body = md_to_html(it["text"], assets)
        orig_html = md_to_html("\n\n".join(orig), assets)
        web.append(
            f'<div class="item">{body}<details class="orig"><summary>original</summary>'
            f'<div class="orig-body">{orig_html}</div></details></div>'
        )
        link = text_fragment_link(post.link, orig[0]) if orig else post.link
        email.append(f'<div class="item">{body}<p class="orig-link"><a href="{html.escape(link, quote=True)}">original ↗</a></p></div>')
        plain.append(it["text"])

    skipped = [it for it in sorted(items, key=lambda x: x["first"]) if not it["keep"]]
    if skipped:
        rows_web = []
        for it in skipped:
            orig = original_blocks(it)
            title, reason = html.escape(it["title"]), html.escape(it["reason"])
            rows_web.append(
                f'<li><details class="orig"><summary>{title} <span class="why">· {reason}</span></summary>'
                f'<div class="orig-body">{md_to_html(chr(10).join(orig).replace(chr(10), chr(10) * 2), assets)}</div></details></li>'
            )
        web.append(f'<details class="skipped"><summary>Skipped {len(skipped)} item{"s" if len(skipped) != 1 else ""}</summary><ul>{"".join(rows_web)}</ul></details>')
        # The skipped list is web-only (behind the toggle); email just points there.

    return link_sections("\n".join(web)), link_sections("\n".join(email)), "\n\n".join(plain)


# ---------------------------------------------------------------------------
# Output: page template, email, site
# ---------------------------------------------------------------------------

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif"
SERIF = "Spectral,Georgia,'Times New Roman',serif"
ACCENT = "#9a6600"

# Modeled on Substack's reading layout: serif body, bold sans headings,
# 728px column, gold quote bar. Email clients that ignore web fonts fall back to Georgia.
PAGE_CSS = f"""
body{{margin:0;background:#fff;color:#363737;}}
.masthead{{border-bottom:1px solid #e6e6e6;padding:14px 20px;text-align:center;
  font-family:{SANS};font-weight:700;font-size:20px;}}
.masthead a{{color:#363737;text-decoration:none;}}
.wrap{{max-width:728px;margin:0 auto;padding:28px 20px 56px;
  font-family:{SERIF};font-size:19px;line-height:1.6;color:#363737;}}
.wrap p{{margin:0 0 20px;}}
h1{{font-family:{SANS};font-size:32px;line-height:1.15;font-weight:700;margin:0 0 14px;}}
h2,h3,h4{{font-family:{SANS};font-weight:700;line-height:1.16;margin:1.6em 0 0.6em;}}
h2{{font-size:21px;}} h3{{font-size:19px;}} h4{{font-size:17px;}}
a{{color:#363737;text-decoration:underline;}}
blockquote{{margin:20px 0;padding:0 0 0 20px;border-left:4px solid {ACCENT};}}
ul,ol{{padding-left:32px;margin:0 0 20px;}} li{{margin:8px 0 0;}} li p{{margin:0 0 8px;}}
hr{{border:none;border-top:1px solid #e6e6e6;margin:32px 0;}}
img{{max-width:100%;height:auto;}}
figure{{margin:28px 0;}} figcaption{{font-family:{SANS};font-size:14px;color:#757575;text-align:center;margin-top:8px;}}
.byline{{font-family:{SANS};font-size:13px;color:#757575;text-transform:uppercase;letter-spacing:0.04em;margin:0 0 6px;}}
.byline strong{{color:#363737;font-weight:600;}}
.meta{{font-family:{SANS};font-size:14px;color:#757575;margin:0 0 28px;padding-bottom:16px;border-bottom:1px solid #e6e6e6;}}
.meta a{{color:#757575;}}
.footer{{font-family:{SANS};font-size:14px;color:#757575;}} .footer a{{color:#757575;}}
.item{{margin:0 0 8px;}}
details.orig{{margin:-12px 0 20px;}}
details.orig > summary, .orig-link{{font-family:{SANS};font-size:12px;color:#a0a0a0;cursor:pointer;list-style:none;text-align:right;}}
details.orig > summary::-webkit-details-marker{{display:none;}}
details.orig > summary:hover{{color:#757575;}}
.orig-link{{margin:-14px 0 20px;}} .orig-link a{{color:#a0a0a0;text-decoration:none;}}
.orig-body{{margin-top:8px;padding:12px 16px;background:#f7f7f5;border-radius:6px;font-size:16px;color:#555;}}
.orig-body p:last-child{{margin-bottom:0;}}
details.skipped, div.skipped{{margin-top:40px;padding-top:16px;border-top:1px solid #e6e6e6;font-family:{SANS};font-size:14px;color:#757575;}}
details.skipped > summary{{cursor:pointer;}}
.skipped ul{{list-style:none;padding:0;}} .skipped li{{margin:6px 0;}} .skipped a{{color:#757575;}}
.skipped details.orig{{margin:0;}} .skipped details.orig > summary{{text-align:left;font-size:14px;color:#363737;}}
.why{{color:#a0a0a0;}}
"""
FONT_LINK = '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Spectral:ital,wght@0,400;0,600;1,400&display=swap" rel="stylesheet">'


def render_page(post: Post, body_html: str, web_url: str | None, for_email: bool) -> str:
    links = [f'<a href="{html.escape(post.link, quote=True)}">Read the original</a>']
    if for_email and web_url:
        links.append(f'<a href="{html.escape(web_url, quote=True)}">View in browser</a>')
    feed_home = re.sub(r"(https?://[^/]+).*", r"\1", post.link)
    date = post.published[:16].rstrip(" ,")
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(post.title)}</title>{FONT_LINK}<style>{PAGE_CSS}</style></head>
<body>
<div class="masthead"><a href="{html.escape(feed_home, quote=True)}">{html.escape(post.feed_name)}</a></div>
<div class="wrap">
<h1>{html.escape(post.title)}</h1>
<p class="byline">{html.escape(date)} · adapted by Claude</p>
<p class="meta">{" · ".join(links)}</p>
{body_html}
<hr><p class="footer">{" · ".join(links)}</p>
</div></body></html>
"""


def slugify(title: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return s[:80] or "post"


def send_email(cfg: dict, post: Post, page_html: str, markdown_text: str) -> None:
    sender = os.environ.get("GMAIL_ADDRESS") or cfg["gmail_address"]
    password = os.environ["GMAIL_APP_PASSWORD"]
    to = os.environ.get("EMAIL_TO") or cfg.get("email_to") or sender
    msg = EmailMessage()
    msg["Subject"] = f"{cfg.get('subject_prefix', '')}{post.title}"
    msg["From"] = f"Newsletter adaptor <{sender}>"
    msg["To"] = to
    msg.set_content(f"{post.title}\n\nOriginal: {post.link}\n\n{markdown_text}")
    msg.add_alternative(page_html, subtype="html")
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as s:
        s.login(sender, password)
        s.send_message(msg)
    print(f"  emailed {to}", flush=True)


def update_site_index(state: dict) -> None:
    entries = sorted(state.get("published", []), key=lambda e: e["date"], reverse=True)
    def item(e):
        if e.get("file"):
            title = f'<a href="posts/{html.escape(e["file"])}">{html.escape(e["title"])}</a>'
            extra = f' · <a href="{html.escape(e["original"], quote=True)}">original</a>'
            extra += f' · ${e["cost"]["usd"]:.2f}' if e.get("cost") else ""
        else:
            title = f'<a href="{html.escape(e["original"], quote=True)}">{html.escape(e["title"])}</a>'
            extra = " · original, not adapted"
        return f'<li>{title}<div class="byline">{html.escape(e["feed"])} · {html.escape(e["date"][:10])}{extra}</div></li>'

    items = "\n".join(item(e) for e in entries)
    total = sum(e["cost"]["usd"] for e in entries if e.get("cost"))
    summary = f'<p class="byline">{len(entries)} posts · ${total:.2f} in Claude API costs</p>' if total else ""
    (SITE_DIR / "index.html").write_text(f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Adapted newsletters</title>{FONT_LINK}<style>{PAGE_CSS}
ul.posts{{list-style:none;padding:0;}} ul.posts li{{margin:0 0 22px;}}
ul.posts > li > a{{font-family:{SANS};font-weight:700;font-size:21px;text-decoration:none;}}
ul.posts .byline a{{color:#757575;}}</style></head>
<body><div class="masthead">Adapted newsletters</div><div class="wrap">{summary}<ul class="posts">
{items}
</ul></div></body></html>
""")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def wants_adapting(post: Post, feed_cfg: dict) -> bool:
    pats = feed_cfg.get("adapt_titles")
    return not pats or any(re.search(p, post.title) for p in pats)


def original_link(post: Post, feed_cfg: dict) -> str:
    """Link to the canonical original, even when the post was read from a mirror."""
    tmpl = feed_cfg.get("original_link")
    if not tmpl:
        return post.link
    slug = post.link.rstrip("/").rsplit("/", 1)[-1]
    return tmpl.format(slug=slug)


def list_only(post: Post, feed_cfg: dict, state: dict) -> None:
    """Add a post we don't adapt to the index, linking straight to the original."""
    date = (post.published_at or dt.datetime.now(dt.timezone.utc)).strftime("%Y-%m-%d")
    published = [e for e in state.get("published", []) if e["title"] != post.title]
    published.append({"title": post.title, "feed": post.feed_name, "date": date, "file": None, "original": post.link})
    state["published"] = published
    update_site_index(state)
    print(f"Listed without adapting: {post.title}", flush=True)


def process(post: Post, feed_cfg: dict, cfg: dict, state: dict, client, *, dry_run: bool, send: bool) -> None:
    post.link = original_link(post, feed_cfg)
    if not wants_adapting(post, feed_cfg):
        if not dry_run and cfg.get("publish_web", True):
            list_only(post, feed_cfg, state)
        return
    print(f"Adapting: {post.title} ({post.link})", flush=True)
    reader_prompt = re.sub(r"<!--.*?-->", "", (HERE / feed_cfg["prompt"]).read_text(), flags=re.S).strip()
    text, assets = tokenize_html(post.html)
    print(f"  source: {len(text):,} chars, {len(assets.links)} links, {len(assets.images)} images", flush=True)
    if feed_cfg.get("mode", "rewrite") == "items":
        body, email_body, adapted_md, cost = adapt_items(client, cfg, reader_prompt, post, text, assets)
    else:
        adapted_md, cost = rewrite_post(client, cfg, reader_prompt, post, text)
        body = email_body = detokenize(adapted_md, assets)

    date = (post.published_at or dt.datetime.now(dt.timezone.utc)).strftime("%Y-%m-%d")
    fname = f"{date}-{slugify(post.title)}.html"
    base = (cfg.get("pages_base_url") or "").rstrip("/")
    web_url = f"{base}/posts/{fname}" if base and cfg.get("publish_web", True) else None

    if dry_run:
        PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
        fname = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d-%H%M-") + slugify(post.title) + ".html"
        out = PREVIEW_DIR / fname
        out.write_text(render_page(post, body, None, for_email=False))
        (PREVIEW_DIR / (fname[:-5] + ".md")).write_text(adapted_md + f"\n\n<!-- cost: {json.dumps(cost)} -->\n")
        files = sorted((f.name for f in PREVIEW_DIR.glob("*.html") if f.name != "index.html"), reverse=True)
        items = "\n".join(f'<li><a href="{html.escape(f)}">{html.escape(f[:-5])}</a></li>' for f in files)
        (PREVIEW_DIR / "index.html").write_text(
            f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>Previews</title><style>{PAGE_CSS}</style></head>'
            f'<body><div class="wrap"><h1>Previews</h1><ul>{items}</ul></div></body></html>\n'
        )
        print(f"  dry run: wrote {out}", flush=True)
        return

    if send:
        send_email(cfg, post, render_page(post, email_body, web_url, for_email=True), adapted_md)

    if cfg.get("publish_web", True):
        (SITE_DIR / "posts").mkdir(parents=True, exist_ok=True)
        (SITE_DIR / "posts" / fname).write_text(render_page(post, body, None, for_email=False))
        published = [e for e in state.get("published", []) if e["file"] != fname]
        published.append({"title": post.title, "feed": post.feed_name, "date": date, "file": fname, "original": post.link, "cost": cost})
        state["published"] = published
        update_site_index(state)



def report_error(text: str) -> None:
    """Print an error; inside GitHub Actions it also shows as an annotation on the run page."""
    print(f"ERROR: {text}", file=sys.stderr, flush=True)
    if os.environ.get("GITHUB_ACTIONS"):
        one_line = text.replace("%", "%25").replace("\r", "").replace("\n", " ")
        print(f"::error::{one_line[:1000]}", flush=True)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true", help="write a preview to newsletter/site/previews/, send nothing, save no state")
    ap.add_argument("--url", help="process this post (must be in a configured feed), even if already seen")
    ap.add_argument("--latest", action="store_true", help="process the newest post of each feed, even if already seen")
    ap.add_argument("--no-email", action="store_true", help="don't send email")
    ap.add_argument("--since-days", type=int, help="(re)process every post from the last N days and mark the whole feed as seen; no email unless --email")
    ap.add_argument("--email", action="store_true", help="with --since-days, also email each post")
    args = ap.parse_args()

    import anthropic

    cfg = load_json(CONFIG_PATH, {})
    state = load_json(STATE_PATH, {})
    state.setdefault("seen", {})
    client = anthropic.Anthropic()
    send = cfg.get("send_email", True) and not args.no_email and (args.email or not args.since_days)
    failures = 0

    for feed_cfg in cfg["feeds"]:
        url = feed_cfg["url"]
        try:
            posts = fetch_feed(feed_cfg)
        except Exception as e:
            failures += 1
            report_error(f"Could not fetch {url}: {e!r}")
            continue
        seen = state["seen"].setdefault(url, [])
        if args.url:
            want = args.url.rstrip("/")
            todo = [p for p in posts if p.link.rstrip("/") == want or slugify(p.title) in want]
        elif args.latest:
            todo = [p for p in posts if wants_adapting(p, feed_cfg)][:1]
        elif args.since_days:
            cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=args.since_days)
            done = {re.sub(r"[^a-z0-9]+", " ", e["title"].lower()).strip() for e in state.get("published", [])}
            recent = [p for p in posts if p.published_at and p.published_at >= cutoff]
            todo = [p for p in recent if post_key(p) not in done]  # skip posts already on the web copy
            if not args.dry_run:  # older posts count as seen, so the next run doesn't email them
                seen.extend(post_key(p) for p in posts if p not in recent and post_key(p) not in seen)
        elif not seen:
            # First run for this feed: only adapt the newest post(s), mark the rest as seen.
            backlog = cfg.get("first_run_backlog", 1)
            todo = posts[:backlog]
            if not args.dry_run:
                seen.extend(post_key(p) for p in posts[backlog:])
        else:
            todo = [p for p in posts if post_key(p) not in seen]
        if not args.since_days:
            todo = todo[: cfg.get("max_posts_per_run", 3)]
        todo = list(reversed(todo))  # oldest first
        print(f"{url}: {len(posts)} posts in feed, {len(todo)} to adapt", flush=True)

        for post in todo:
            try:
                process(post, feed_cfg, cfg, state, client, dry_run=args.dry_run, send=send)
            except Exception as e:  # keep going with other posts; retry this one next run
                failures += 1
                report_error(f"Failed on '{post.title}': {e!r}")
                continue
            if not args.dry_run and post_key(post) not in seen:
                seen.append(post_key(post))
                save_json(STATE_PATH, state)
        if not args.dry_run:
            save_json(STATE_PATH, state)

    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
