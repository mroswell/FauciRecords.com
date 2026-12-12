"""Ingest a deposition/transcript PDF into committed per-page text that PRESERVES
the printed page and line numbers (no reflow) — for kind="transcript" releases
such as the Conrad deposition.

Uses `pdftotext -layout` (which keeps the 1–25 line numbers and column spacing),
falling back to Tesseract only on near-empty pages (e.g. a scanned cover). Strips
the release stamp and the court-reporter footer, and captures each page's printed
"Page N" label.

Writes site/data/text/<slug>/pNNNN.txt and a _pages.json manifest:
    {page: {"label": "Page 8"|null, "text": "...", "ocr": false}}

Run directly to (re)ingest the Conrad deposition:  python3 ingest_transcript.py
"""
import os
import re
import json
import subprocess
from config import ROOT, TEXT_DIR, OCR_CHAR_THRESHOLD, OCR_DPI

SOURCES_DIR = os.path.join(ROOT, "sources")

# Lines dropped from transcript pages: the release stamp and the court-reporter
# footer boilerplate (Lexitas). Extend as new footer variants appear.
_DROP_SUBSTR = (
    "Released by Chairman Rand Paul",
    "Entered into the record by Chairman Rand Paul",
    "Lexitas", "lexitaslegal.com", "855-204-8184",
    "Firm Registration", "Nevada Registration", "licensed where required",
)
_PAGE_LABEL = re.compile(r"^\s*Page\s+(\d+)\s*$")
_YVER = re.compile(r"^\s*YVer1f\s*$")


def _pagecount(src):
    out = subprocess.run(["pdfinfo", src], capture_output=True, text=True).stdout
    for line in out.splitlines():
        if line.startswith("Pages:"):
            return int(line.split()[1])
    return 0


def _pdftotext(src, page):
    r = subprocess.run(
        ["pdftotext", "-layout", "-f", str(page), "-l", str(page), src, "-"],
        capture_output=True, text=True,
    )
    return r.stdout


def _ocr(src, page):
    tmp = os.path.join(TEXT_DIR, f"_ocr_{page:04d}")
    subprocess.run(
        ["pdftoppm", "-f", str(page), "-l", str(page), "-r", str(OCR_DPI),
         "-png", "-singlefile", src, tmp],
        check=True,
    )
    png = tmp + ".png"
    r = subprocess.run(["tesseract", png, "-", "--psm", "6"],
                       capture_output=True, text=True)
    try:
        os.remove(png)
    except OSError:
        pass
    return r.stdout


def _nonspace(s):
    return len(re.sub(r"\s+", "", s))


def _clean(raw):
    """Return (label, text): strip stamp/footer lines and capture the 'Page N'
    label. Line numbers and intra-line spacing are preserved verbatim."""
    label = None
    kept = []
    for line in raw.splitlines():
        s = line.strip()
        if not s:
            kept.append("")
            continue
        if any(sub in line for sub in _DROP_SUBSTR):
            continue
        if _YVER.match(s):
            continue
        m = _PAGE_LABEL.match(line)
        if m and label is None:
            label = "Page " + m.group(1)
            continue
        kept.append(line.rstrip())
    text = re.sub(r"\n{3,}", "\n\n", "\n".join(kept)).strip("\n")
    return label, text


def ingest(slug, source_filename, pages=None):
    src = os.path.join(SOURCES_DIR, source_filename)
    if not os.path.exists(src):
        raise SystemExit(f"source not found: {src} (is it in sources/?)")
    n = pages or _pagecount(src)
    outdir = os.path.join(TEXT_DIR, slug)
    os.makedirs(outdir, exist_ok=True)
    manifest = {}
    for p in range(1, n + 1):
        raw = _pdftotext(src, p)
        ocr = _nonspace(raw) < OCR_CHAR_THRESHOLD
        if ocr:
            raw = _ocr(src, p)
        label, text = _clean(raw)
        with open(os.path.join(outdir, f"p{p:04d}.txt"), "w") as fh:
            fh.write(text + "\n")
        manifest[p] = {"label": label, "text": text, "ocr": ocr}
        print(f"{slug} p{p:04d}: {'OCR ' if ocr else 'text'} "
              f"{_nonspace(text):>5} chars  {label or ''}")
    with open(os.path.join(outdir, "_pages.json"), "w") as fh:
        json.dump(manifest, fh, indent=2)
    print(f"→ {n} pages → {outdir}")
    return manifest


if __name__ == "__main__":
    ingest("2026-12-09_conrad-deposition",
           "2026.12.09_Conrad-Deposition-Transcript.pdf", 60)
