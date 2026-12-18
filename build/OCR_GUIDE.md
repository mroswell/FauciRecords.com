# Improving OCR quality (vision re-OCR guide)

Scanned pages were first OCR'd with Tesseract, which misreads glyphs and inserts
stray characters. A vision model (Claude) re-reads the page image and produces a
far more accurate transcription. This guide is the repeatable workflow.

## The one rule that matters most: transcribe faithfully, don't "correct"
This is a **neutral archive**. Preserve the source exactly — **including the
authors' own typos.**

Worked example: Fauci's diary says *"deomization of Peter Dascak."* That looks
wrong, but it is **in the source** — his own typos, quoted verbatim by the
committee (confirmed by Tesseract *and* the vision model independently reading it
the same way, by the quotation marks around it, and by the underlying diary
entry). We must **not** change it to "demonization of Peter Daszak." The vision
pass's value is removing **OCR artifacts** (e.g. Tesseract had inserted a stray
"e": *"a e lab leak"* → corrected to *"a lab leak"*), not fixing the author.

The `DOC_PROMPT` in `vision_ocr.py` already says: transcribe verbatim, do not
correct spelling. Keep it that way.

## The tool
`build/vision_ocr.py --mode document` re-OCRs a scanned prose PDF and overwrites
the committed per-page text at `site/data/text/<slug>/pNNNN.txt`. It has
exponential-backoff retry on transient API errors (overloaded / 429 / 5xx), so
big batches ride through rate limits. `ANTHROPIC_API_KEY` is read from the env
only (never hard-coded).

## Workflow to re-OCR one release
```bash
# 1. Get the source PDF into sources/ (git-ignored). Most live in the private repo:
cp ~/Projects/fauci-investigation/documents/<FILE>.pdf sources/

# 2. Re-OCR (run big ones in the background). Key is read inline from your .env:
cd build
ANTHROPIC_API_KEY="$(grep -E '^ANTHROPIC_API_KEY=' ~/Projects/vaccines/committeecomments.com/.env | head -1 | cut -d= -f2- | tr -d '"')" \
  python3 vision_ocr.py --mode document \
    --pdf ../sources/<FILE>.pdf --slug <SLUG> --first 1 --last <N> \
    --model claude-sonnet-4-6

# 3. Rebuild the document data + search index:
python3 build_data.py && node pagefind/index.mjs

# 4. Deploy (bump cache version on frontend changes is NOT needed here — only data changed):
cd .. && git add site/data/text/<SLUG> site/data site/pagefind build/vision_ocr.py
git commit -m "Vision re-OCR: <release> (document mode)"
git checkout main && git merge --ff-only consolidate-releases && git push origin main && git checkout consolidate-releases
```

## Model + cost
- **claude-sonnet-4-6** — best for prose/diaries (used on Missing Pages; excellent). ~1.3¢/page.
- **claude-haiku-4-5-20251001** — cheaper bulk, still good (used on the texts). ~0.3¢/page.
- Rough totals: the diaries below (~1,965 pp) ≈ **$25 Sonnet / $6 Haiku**.

## Candidate releases (scanned → re-OCR), with source-PDF location
| Release (slug) | Pages | Source PDF is in | Priority |
|---|---:|---|---|
| 2026-10-14_missing-pages-diary | 124 | sources/ | ✅ DONE (Sonnet) |
| 2026-10-06_tonys-diary-missing-years | 204 | sources/ | ✅ DONE (Sonnet) |
| 2026-08-05_tonys-diary-prequel | 465 | sources/ | ✅ DONE (Sonnet) |
| 2026-07-23_baric-transcribed-interview | 155 | sources/ | ✅ DONE (Sonnet) |
| 2026-07-24_tonys-diary | 1141 | sources/ | ✅ DONE (Haiku) |
| 2026-06-05_nih-monkeypox-warnings | 19 | sources/ | ✅ DONE (Haiku) |
| 2026-09-28_ebola-niaid-research | 26 | sources/ | ✅ DONE (Haiku) |
| 2026-07-20_cbp-daszak | 41 | sources/ | ✅ DONE (Haiku) |
| 2026-07-20_daszak-cbp-fbi | 23 | sources/ | ✅ DONE (Haiku) |

**Emails — confirmed text-layer, do NOT re-OCR.** The conrad-email-* PDFs have a
real digital text layer (verified: `pdftotext` returns full text), so the
committed text is exact. Their high "garble" heuristic score was a false
positive from the `[E]`/`[C]` NIH office codes + `[REDACTED]` markers (real
content). A vision pass tested WORSE (misread names: Eloise→Elinse). Skip.

Larger exhibit collections (Gates 1,375 pp; Omnibus 496 pp) are shown as
**cited-passage excerpts**, so if you re-OCR them, only the cited pages matter —
not the whole doc.

**Already clean — do NOT re-OCR** (they have a real digital text layer, not
Tesseract): the **emails** and the **Slack** logs.

## Suggested order
Diaries first (Missing Years → Prequel → Baric interview → the big Tony's Diary),
then the small packages. Run each in the background; rebuild + deploy per release
so you see improvements incrementally.

## Verify after each run
Spot-check a known passage (e.g. a quoted phrase) before/after, and confirm the
page text no longer has obvious OCR garbage (stray single letters, broken words)
— while the authors' genuine typos remain intact.

## Resume point (as of this guide)
Missing Pages diary re-OCR'd + deployed. `vision_ocr.py` has `--mode document`,
retry/backoff, and `import re` fixed. API key verified working (Sonnet/Haiku/Opus
all return 200). Next: run the diaries above. See project memory `overnight-run`
and `consolidation-plan` for the broader state.
