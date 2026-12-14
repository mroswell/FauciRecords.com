# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A self-contained static website ("The Fauci Records", **faucirecords.com**) presenting
the primary-source documents Chairman Rand Paul has released from his HSGAC oversight
investigations — ~22 dated releases, newest-first, each linking to its original on
paul.senate.gov. Scanned pages are OCR'd; exhibit packets are split into per-document
PDFs. Some releases have purpose-built readers (deposition transcript with page/line
numbers; a texts/phone-thread reader; an email inbox; a Slack chat).

**Editorial stance is deliberately neutral.** The site presents claims as quoted in
the release and does not editorialize. "Editor's notes" are neutral, dated factual
context, hidden by default. Preserve this stance in any content change.

## Commands

```bash
cd build && ./build.sh    # render (Aug29 + Conrad scans) → OCR/extract → ingest transcripts → split → data → Pagefind
```

Per-release / reader tooling (run as needed, then re-run `build_data.py` + `node pagefind/index.mjs`):

- `ingest_transcript.py` — OCR a transcript PDF preserving printed page/line numbers.
- `parse_emails.py --slugs … --out … --title …` — email text layer → threaded inbox JSON (+ `pdfimages` photo extraction).
- `parse_slack.py --slug … --title …` — Slack-export text → chat JSON.
- `vision_ocr.py --pdf … --slug … --first N --last M [--model …]` — vision-model OCR for scanned message screenshots (needs `ANTHROPIC_API_KEY`; emits ISO timestamps).

Requires CLI tools: `qpdf`, `pdftoppm`/`pdftotext`/`pdfimages` (poppler), `tesseract`,
`python3`, Node (for Pagefind; `pip install anthropic` for `vision_ocr.py`). Preview over
http (search + reader `fetch()`s need it): `cd site && python3 -m http.server 8000`.

## Architecture

**`build/releases.py` is the release registry** — date, title, event, neutral summary,
verified `source_url`, `kind` (`exhibits`/`continuous`/`transcript`), `section`
(`fauci`/`censorship`), `link_only`, `parts`. The Aug 29 package's exhibits + 5 claims
live in `build/manifest.py`; **every other release is a module under
`build/backfill/<slug>.py`**, exposing a `RELEASE` dict, auto-loaded by `releases.py`.
Editorial stance is **neutral** (see `build/NEUTRALIZATION_STYLE.md`): attribute charges
and characterizations, keep evidentiary quotes, drop advocacy adjectives/amplified
profanity. Never hand-edit generated files in `site/data/` or `site/documents/`.

OCR text is committed under `site/data/text/<slug>/pNNNN.txt` — **it is the source of
record** (the large source PDFs are git-ignored in `sources/` and can't be regenerated
locally). Only small per-document split PDFs are published; big continuous docs link to
their original.

`build_data.py` assembles `site/data/data.js` (`window.__DATA__`) + `releases.json`: per
release it emits claims, cited passages (excerpt + split PDF), the full document (≤80pp,
or ≤200pp for claim-less archives), or a transcript (page scans + page/line numbers).
`reflow.py`/`corrections.py` clean the Aug 29 text.

**Readers** (their data is NOT inlined into data.js, to keep it lean):
- `messages.html` + `assets/messages.js` ← `site/data/messages/<slug>.json` (vision OCR
  via `vision_ocr.py`). Phone thread; bubble side driven by sent/received.
- `email.html` + `assets/email.js` ← `site/data/emails/<id>.json` (`parse_emails.py`).
  Gmail-style inbox; hash-routed threads (Back button works); photos from
  `site/assets/emails/<slug>/`.
- `chat.html` + `assets/chat.js` ← `site/data/chat/<slug>.json` (`parse_slack.py`).

**Search:** `build/pagefind/index.mjs` (Pagefind Node API) indexes every release's full
text → `site/pagefind/` (sharded, committed, lazy-loaded). Texts/emails are indexed from
the readers' JSON (the good OCR), not the lossy Tesseract text; email threads are
deep-linked (`email.html#tN`).

**Frontend is dependency-free vanilla JS.** `assets/app.js` renders the release index
(`index.html`), release pages (`release.html?id=`), and exhibit pages (`exhibit.html?id=`
— **these URLs are preserved**). Asset URLs carry a `?v=N` query, bumped on frontend
changes to bypass browser cache. Editor's-notes toggle via the `show-notes` body class.

## Deployment

Pushing to `main` triggers `.github/workflows/deploy.yml`, which publishes the `site/`
directory to GitHub Pages. Custom domain is `faucirecords.com` (via `site/CNAME`).
`check-domain.sh` is a local-only helper (gitignored) that polls until the domain goes
live.
