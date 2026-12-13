#!/usr/bin/env bash
# Full build: render Aug-29 pages, OCR/extract text, ingest transcripts, split
# PDFs, assemble release data, and build the Pagefind search index.
# Idempotent — safe to re-run after editing manifest.py / releases.py.
#
# Source release PDFs live in ../sources/ (git-ignored). Stages that read a
# source PDF skip gracefully if it is absent, so a checkout without the large
# originals can still rebuild data from the committed OCR text.
set -euo pipefail
cd "$(dirname "$0")"

echo "==> [1/6] Rendering page images (Aug-29 + Conrad scans)"
python3 render_pages.py
python3 - <<'PY'
import os, render_pages as rp
from config import ROOT
src = os.path.join(ROOT, "sources", "2026.12.09_Conrad-Deposition-Transcript.pdf")
if os.path.exists(src):
    rp.render_release(src, "2026-12-09_conrad-deposition", 60)
else:
    print("  (skip Conrad scans: source PDF not in sources/)")
PY

echo "==> [2/6] Extracting Aug-29 text (OCR where needed)"
python3 extract_text.py

echo "==> [3/6] Ingesting deposition transcripts"
python3 ingest_transcript.py

echo "==> [4/6] Splitting Aug-29 PDF by exhibit"
python3 split_pdf.py

echo "==> [5/6] Building release data (data.js, releases.json)"
python3 build_data.py

echo "==> [6/6] Building Pagefind search index"
node pagefind/index.mjs

echo "==> Done."
