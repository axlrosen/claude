"""Offline tests: no network, no API calls. Run: python -m pytest newsletter/tests"""
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import adaptor  # noqa: E402

SAMPLE = """
<h4>Table of Contents</h4><p>Intro text with <a href="https://example.com/a">a link</a>.</p>
<div class="captioned-image-container"><figure><a class="image-link" href="https://cdn.example/full.png">
<div class="image2-inset"><picture><source srcset="https://cdn.example/x.webp"><img src="https://cdn.example/img.png" alt="chart"></picture></div></a>
<figcaption>A chart</figcaption></figure></div>
<div class="twitter-embed" data-attrs='{"url":"https://x.com/someone/status/1","full_text":"Hot take here","name":"Some One","username":"someone"}'></div>
<div class="subscription-widget-wrap"><p>Subscribe now!</p></div>
<h4>Section Two</h4><p>More <a href="https://example.com/b">stuff</a>.</p>
"""


def test_tokenize_roundtrip():
    text, assets = adaptor.tokenize_html(SAMPLE)
    assert "https://" not in text, text
    assert "[[IMG1]]" in text
    assert "Subscribe now" not in text
    assert "Hot take here" in text
    assert set(assets.links.values()) >= {"https://example.com/a", "https://example.com/b", "https://x.com/someone/status/1"}
    out = adaptor.detokenize(text + "\n\nBogus [made up](L999).", assets)
    assert 'href="https://example.com/a"' in out
    assert 'src="https://cdn.example/img.png"' in out
    assert "<figcaption" in out and "A chart" in out
    assert "L999" not in out and "made up" in out


def test_chunking_keeps_all_text():
    text = "\n\n".join(f"#### S{i}\n\n" + "word " * 500 for i in range(20))
    chunks = adaptor.chunk_sections(adaptor.split_sections(text), 6000)
    assert len(chunks) > 1
    assert all(len(c) <= 6000 for c in chunks)
    assert sum(c.count("#### S") for c in chunks) == 20


class FakeStream:
    def __init__(self, kw):
        self.kw = kw

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def get_final_message(self):
        content = self.kw["messages"][0]["content"]
        body = content.split("<post>\n", 1)[1].rsplit("\n</post>", 1)[0]
        return SimpleNamespace(
            stop_reason="end_turn",
            content=[SimpleNamespace(type="text", text="## Key points\n\n- one\n\n" + body)],
            usage=SimpleNamespace(input_tokens=1000, output_tokens=500),
            model="claude-opus-5-5",
        )


def test_process_dry_run(tmp_path, monkeypatch):
    monkeypatch.setattr(adaptor, "PREVIEW_DIR", tmp_path)
    client = SimpleNamespace(beta=SimpleNamespace(messages=SimpleNamespace(stream=lambda **kw: FakeStream(kw))))
    post = adaptor.Post("Feed", "g1", "My Post", "https://example.com/p", "Thu, 11 Dec 2026", SAMPLE)
    cfg = {"model": "m", "chunk_chars": 200}
    adaptor.process(post, {"prompt": "prompts/zvi.md"}, cfg, {}, client, dry_run=True, send=False)
    html_files = [f for f in tmp_path.glob("*.html") if f.name != "index.html"]
    assert len(html_files) == 1
    page = html_files[0].read_text()
    assert 'href="https://example.com/b"' in page and "cdn.example/img.png" in page


def test_cost():
    c = adaptor.cost_of([{"model": "claude-opus-5-5", "input_tokens": 50_000, "output_tokens": 10_000}], {"model": "claude-opus-5-5"})
    assert c["usd"] == 0.4


def test_toc_links_point_inside():
    assets = adaptor.Assets()
    k1 = assets.add_link("https://thezvi.substack.com/i/227692198/new-math")
    k2 = assets.add_link("https://thezvi.substack.com/i/227692198/chip-city")
    out = adaptor.detokenize(f"- [New Math]({k1})\n- [Chip City]({k2})\n\n## New Math\n\ntext", assets)
    assert 'href="#new-math"' in out and 'id="new-math"' in out
    assert 'href="https://thezvi.substack.com/i/227692198/chip-city"' in out  # skipped section


def test_renamed_heading_still_matches():
    assert adaptor._match_anchor("open-weights-are-unsafe-and-nothing-can-fix-this", {"open-weights-and-cryptography", "new-math"}) == "open-weights-and-cryptography"
    assert adaptor._match_anchor("chip-city", {"new-math"}) is None


def test_render_items():
    text, assets = adaptor.tokenize_html(SAMPLE)
    blocks = adaptor.split_blocks(text)
    # blocks: 1 TOC heading, 2 intro, 3 image, 4 tweet quote, 5 heading, 6 more stuff
    items = [
        {"title": "Intro", "first": 2, "last": 3, "keep": True, "reason": "news", "text": "Intro, [linked](L1).\n\n[[IMG1]]"},
        {"title": "Hot take", "first": 4, "last": 4, "keep": False, "reason": "dunking", "text": ""},
        {"title": "Stuff", "first": 6, "last": 6, "keep": True, "reason": "useful", "text": "More [stuff](L3)."},
    ]
    post = adaptor.Post("F", "g", "T", "https://thezvi.substack.com/p/t", "", "")
    web, email, plain = adaptor.render_items(post, blocks, items, assets)
    assert web.count("<details class=\"orig\">") == 3  # 2 kept + 1 skipped
    assert 'id="section-two"' in web and "Skipped 1 item" in web
    assert "#:~:text=" in email and "original" in email
    assert 'href="https://example.com/a"' in web and "cdn.example/img.png" in web
    assert "Hot take" not in email  # skipped list is web-only
