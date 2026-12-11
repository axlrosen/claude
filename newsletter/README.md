# Newsletter adaptor

Watches newsletter RSS feeds, rewrites each new post with Claude using a prompt
you write, then emails you the adapted version and publishes a web copy.
It starts with Zvi Mowshowitz's Substack (thezvi.substack.com).

## How it works

1. A GitHub Actions workflow (`.github/workflows/newsletter.yml`) runs hourly.
2. `adaptor.py` reads each feed in `config.json` and finds posts not yet listed
   in `state.json`.
3. The post's HTML is turned into Markdown in which every link becomes a short
   token (`L12`) and every image a placeholder (`[[IMG3]]`). Long posts are split
   at section headings into parts of about 60,000 characters, adapted in parallel.
4. Claude rewrites each part following your prompt file. Tokens are then swapped
   back for the real URLs, so links and images work in the result.
5. The result is emailed to you through Gmail, and saved under `site/`, which the
   workflow deploys to GitHub Pages at `https://axlrosen.github.io/claude/newsletter/`.

## Changing what you get

Edit `prompts/zvi.md` in plain English. Pushing a change to it runs a preview on
the newest post (no email), published under
`https://axlrosen.github.io/claude/newsletter/previews/` a few minutes later.

To have a post redone with the new prompt and emailed, run the workflow by hand
(Actions tab, "Newsletter adaptor", "Run workflow") with mode `latest`, or mode
`url` and the post's URL.

## Catching up on older posts

Run the workflow by hand with mode `backfill` and a number of days. It adapts
every post from that period for the web copy (no email) and marks the rest of
the feed as seen. A pushed commit whose message contains `[backfill 7]` does the
same. All adapted posts are listed at `https://axlrosen.github.io/claude/newsletter/`.

## Adding another newsletter

Add an entry to `feeds` in `config.json` with the feed URL (Substack feeds are
`https://NAME.substack.com/feed`) and a new prompt file under `prompts/`.
`fallback_urls` lists other official copies of the same newsletter to read when
the main feed can't be reached. Substack refuses requests from GitHub's servers,
so Zvi's posts are read from his WordPress mirror (thezvi.wordpress.com).

## Settings

`config.json`:

| Key | Meaning |
|---|---|
| `model`, `effort` | Claude model and effort level (`low`, `medium`, `high`) |
| `chunk_chars` | Size of each part for long posts |
| `max_posts_per_run` | Cap on posts adapted per run |
| `first_run_backlog` | On a feed's first run, adapt this many of the newest posts and skip older ones |
| `send_email`, `subject_prefix` | Email on/off and subject prefix |
| `gmail_address`, `email_to` | Gmail account that sends (it needs the app password) and who receives |
| `publish_web`, `pages_base_url` | Web copy on/off and its address |

Repository secrets: `ANTHROPIC_API_KEY` and `GMAIL_APP_PASSWORD`. Set the repository variable `PUBLISH_PAGES` to `false` to skip
the Pages deploy.

GitHub Pages must be turned on once: Settings, Pages, Source: "GitHub Actions".
Because this repository is public, the web copies are public too.

## Running locally

```sh
pip install -r newsletter/requirements.txt
export ANTHROPIC_API_KEY=...
python newsletter/adaptor.py --latest --dry-run   # writes newsletter/preview/
python -m pytest newsletter/tests                  # offline tests
```

## Cost

A typical long Zvi post is roughly 30,000 to 60,000 input tokens. With Claude
Opus 5.5 at medium effort, expect very roughly $0.30 to $1 per post.
