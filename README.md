# The Fauci Records — static archive

A self-contained website presenting the primary-source documents Chairman Rand
Paul has released from his HSGAC oversight investigations. Releases are listed
newest-first; each links to its original on paul.senate.gov. Scanned pages are
OCR'd; some releases have purpose-built readers.

Live at **faucirecords.com** (GitHub Pages, deployed from `main`).

## What's here

```
sources/   # release PDFs (git-ignored; large originals live on paul.senate.gov)
build/     # the build pipeline (Python + a Node Pagefind indexer)
site/      # the static website (this is what deploys)
```

`site/` is fully static — deploy it to GitHub Pages / any host, or open
`site/index.html` for the release list (search needs a local server:
`cd site && python3 -m http.server 8000`).

## Content model

`build/releases.py` is the source of truth for release metadata (date, title,
event, neutral summary, verified `source_url`, `kind`, `section`). The Aug 29
package's exhibits + 5 claims live in `build/manifest.py`; every other release
is a module under `build/backfill/<slug>.py` (auto-loaded). Editorial stance is
**neutral** — see `build/NEUTRALIZATION_STYLE.md` and CLAUDE.md.

OCR text is committed under `site/data/text/<slug>/` (it's the source of record,
since the big source PDFs are git-ignored and can't be regenerated locally).

## Readers

Beyond the standard release pages, some releases have tailored views:

- **Deposition transcript** — page scans + original page/line numbers.
- **Texts** (`messages.html`) — a phone-thread reader. The Conrad texts were
  re-OCR'd with a vision model (`build/vision_ocr.py`) because Tesseract dropped
  the white-on-blue "sent" bubbles; data in `site/data/messages/<slug>.json`.
- **Emails** (`email.html`) — a Gmail-style inbox parsed from the clean email
  text layer (`build/parse_emails.py`), with embedded photos extracted via
  `pdfimages`; data in `site/data/emails/<id>.json`.
- **Slack** (`chat.html`) — a Slack-style chat reader (`build/parse_slack.py`);
  data in `site/data/chat/<slug>.json`.

## Search

Pagefind (`build/pagefind/index.mjs`, Node API) indexes every release's full
text into a sharded index under `site/pagefind/` — searched client-side with no
large download. The texts/emails are indexed from the readers' data (the good
OCR), not the lossy Tesseract text.

## Rebuilding

Requires `qpdf`, `pdftoppm`/`pdftotext`/`pdfimages` (poppler), `tesseract`,
`python3`, and Node (for Pagefind). From `build/`:

```bash
./build.sh          # render Aug-29 + Conrad scans, OCR/ingest, split, data, Pagefind
```

Per-release tooling (run as needed): `ingest_transcript.py`, `parse_emails.py`,
`parse_slack.py`, `vision_ocr.py` (needs `ANTHROPIC_API_KEY`), then re-run
`build_data.py` + `node pagefind/index.mjs`.

## Deploy

Pushing `main` triggers `.github/workflows/deploy.yml`, which publishes `site/`
to GitHub Pages. Custom domain `faucirecords.com` via `site/CNAME`. Asset URLs
carry a `?v=N` query that is bumped on frontend changes to bypass browser cache.
