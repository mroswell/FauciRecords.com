"""Split source PDFs into one PDF per exhibit (the "split by item" deliverable).

Aug 29 exhibits come from manifest.EXHIBITS (config.SOURCE_PDF). Backfilled
releases declare exhibits with page ranges in releases.py; each exhibit is
extracted from that release's source PDF in sources/ (git-ignored).

Source PDFs are large and not committed, so a release whose source PDF is
absent is skipped with a note — the previously committed split PDFs remain.
"""
import os
import subprocess
from config import SOURCE_PDF, DOCS_DIR, ROOT
from manifest import EXHIBITS
from releases import RELEASES

SOURCES_DIR = os.path.join(ROOT, "sources")
AUG29_SLUG = "2026-08-29_final-hearing-package"


def _split_one(source_pdf, first, last, ex_id):
    out = os.path.join(DOCS_DIR, f"{ex_id}.pdf")
    subprocess.run(
        ["qpdf", source_pdf, "--pages", source_pdf, f"{first}-{last}", "--", out],
        check=True,
    )
    print(f"{ex_id}.pdf  (pages {first}-{last})")


def split():
    os.makedirs(DOCS_DIR, exist_ok=True)

    # Aug 29 (rich, page-image) exhibits from the canonical source PDF.
    if os.path.exists(SOURCE_PDF):
        for ex in EXHIBITS:
            first, last = ex["pages"]
            _split_one(SOURCE_PDF, first, last, ex["id"])

    # Backfilled releases: split each declared exhibit from its own source PDF.
    for r in RELEASES:
        if r["slug"] == AUG29_SLUG or not r.get("exhibits"):
            continue
        src = os.path.join(SOURCES_DIR, r.get("source_pdf") or "")
        if not r.get("source_pdf") or not os.path.exists(src):
            print(f"  (skip splits for {r['slug']}: source PDF not in sources/)")
            continue
        for ex in r["exhibits"]:
            first, last = ex["pages"]
            _split_one(src, first, last, ex["id"])


if __name__ == "__main__":
    split()
