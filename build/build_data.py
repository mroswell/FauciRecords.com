"""Assemble the JSON the front end consumes: claims, exhibits, and a search index.

Reads the per-page extracted text produced by extract_text.py and joins it with
the manifest. Also computes reverse links (which claims each exhibit supports).
"""
import os
import re
import json
from config import DATA_DIR, TEXT_DIR, TOTAL_PAGES, STAMP_PATTERNS, PAGES_DIR
from manifest import META, EXHIBITS, CLAIMS
from corrections import CORRECTIONS, PAGE_OVERRIDES
from reflow import reflow_text, repair_paragraphs
from releases import SITE, RELEASES

AUG29_SLUG = "2026-08-29_final-hearing-package"


def _apply_corrections(page, text, used):
    """Apply source-of-truth OCR fixes (corrections.py) on top of reflowed text."""
    for wrong, right in CORRECTIONS.get(page, []):
        if wrong in text:
            text = text.replace(wrong, right)
            used.add((page, wrong))
    return text


def _load_pages():
    path = os.path.join(TEXT_DIR, "_pages.json")
    with open(path) as fh:
        raw = json.load(fh)
    # keys come back as strings from JSON; reflow the raw line-broken text into
    # readable paragraphs for display and search, then apply corrections on top
    pages = {}
    used = set()
    for k, v in raw.items():
        p = int(k)
        if p in PAGE_OVERRIDES:
            text = PAGE_OVERRIDES[p]           # whole-page replacement (hand-authored)
        else:
            text = _apply_corrections(p, reflow_text(v["text"]), used)
            text = repair_paragraphs(text)     # heal spurious mid-sentence breaks
        pages[p] = {"text": text, "ocr": v["ocr"]}
    # a correction whose `wrong` string was never found is stale — surface it
    for page, pairs in sorted(CORRECTIONS.items()):
        if page in PAGE_OVERRIDES:
            continue
        for wrong, _right in pairs:
            if (page, wrong) not in used:
                print(f"  WARNING: correction for p{page:02d} not applied "
                      f"(string not found): {wrong!r}")
    return pages


def _release_numbers(ex):
    """Printed release (production) number for each page, from the manifest range.
    Handles single ('101') and range ('96-100'); returns None for pages of
    exhibits with no release numbers (the Fauci emails). The stamp itself is a
    front-end constant; only this number varies per page, so only it is stored."""
    first, last = ex["pages"]
    rng = ex.get("release")
    if not rng:
        return {p: None for p in range(first, last + 1)}
    start = int(re.split(r"[–-]", rng)[0].strip())
    return {first + i: start + i for i in range(last - first + 1)}


def _exhibit_pages(ex, pages):
    first, last = ex["pages"]
    rel = _release_numbers(ex)
    out = []
    for p in range(first, last + 1):
        info = pages.get(p, {"text": "", "ocr": False})
        out.append({
            "page": p,
            "release": rel[p],
            "img": f"assets/pages/p{p:02d}.png",
            "thumb": f"assets/pages/p{p:02d}-thumb.png",
            "text": info["text"],
            "ocr": info["ocr"],
        })
    return out


_TLINE = re.compile(r"^\s{0,3}(\d{1,2})\s{2,}(.*)$")


def _load_transcript(slug):
    """Load an ingested transcript (ingest_transcript.py) into display-ready
    pages. Numbered court-reporter pages become {label, lines:[{n,text}]};
    scanned-exhibit pages (no line numbers) become {label, body:[paragraphs]}."""
    path = os.path.join(TEXT_DIR, slug, "_pages.json")
    if not os.path.exists(path):
        print(f"  WARNING: transcript text not found for {slug} (run ingest_transcript.py)")
        return []
    raw = json.load(open(path))
    imgdir = os.path.join(PAGES_DIR, slug)
    has_img = os.path.isdir(imgdir)
    out = []
    for p in sorted(raw, key=int):
        info = raw[p]
        lines, plain = [], []
        for ln in info["text"].split("\n"):
            m = _TLINE.match(ln)
            if m:
                lines.append({"n": int(m.group(1)), "text": re.sub(r"\s{2,}", " ", m.group(2)).strip()})
            elif ln.strip():
                plain.append(ln.strip())
        page = {"page": int(p), "label": info.get("label"), "ocr": info["ocr"]}
        if len(lines) >= 8:
            page["lines"] = lines
        else:
            page["body"] = plain
        if has_img and os.path.exists(os.path.join(imgdir, f"p{int(p):04d}.png")):
            page["img"] = f"assets/pages/{slug}/p{int(p):04d}.png"
            page["thumb"] = f"assets/pages/{slug}/p{int(p):04d}-thumb.png"
        out.append(page)
    return out


FULL_DOC_MAX = 80     # releases with claims/passages <= this many pages show full text
ARCHIVE_DOC_MAX = 200  # claim-less archive releases show full text up to this size
EXCERPT_CAP = 6000    # max chars of OCR excerpt stored per cited passage


def _strip_stamp(text):
    """Drop release-stamp boilerplate lines (kept out of display + search).
    Bates/page numbers are preserved. Runs before reflow so a stamp line is
    never merged into a paragraph."""
    kept = [ln for ln in text.splitlines()
            if not any(pat in ln for pat in STAMP_PATTERNS)]
    return "\n".join(kept)


def _load_pages_map(slug):
    """{page:int -> reflowed text} from committed per-page OCR (pNNNN.txt),
    with the release stamp stripped."""
    d = os.path.join(TEXT_DIR, slug)
    if not os.path.isdir(d):
        print(f"  WARNING: text dir not found for {slug}")
        return {}
    out = {}
    for f in os.listdir(d):
        if re.match(r"p\d+\.txt$", f):
            p = int(re.findall(r"\d+", f)[0])
            with open(os.path.join(d, f)) as fh:
                out[p] = repair_paragraphs(reflow_text(_strip_stamp(fh.read())))
    return out


def _document(pages_map):
    return [{"page": p, "text": pages_map[p]} for p in sorted(pages_map)]


def _excerpt(pages_map, first, last):
    txt = "\n\n".join(pages_map.get(p, "") for p in range(first, last + 1) if pages_map.get(p))
    return txt[:EXCERPT_CAP].rstrip() + ("…" if len(txt) > EXCERPT_CAP else "")


def _passages(r, pages_map, with_excerpt):
    """Cited passages for a backfill release: exhibits (each with a split PDF)
    and highlights (page-anchored). Excerpt text is included only when the full
    document is not shown (large releases), to keep data.js lean."""
    out = []
    for ex in r.get("exhibits", []):
        first, last = ex["pages"]
        p = {"id": ex["id"], "title": ex["title"], "kind": ex.get("kind", "document"),
             "date": ex.get("date"), "summary": ex.get("summary"),
             "pages": [first, last], "pdf": f"documents/{ex['id']}.pdf"}
        if with_excerpt:
            p["excerpt"] = _excerpt(pages_map, first, last)
        out.append(p)
    for h in r.get("highlights", []):
        first, last = h["pages"]
        p = {"id": h["id"], "label": h["label"], "pages": [first, last]}
        if with_excerpt:
            p["excerpt"] = _excerpt(pages_map, first, last)
        out.append(p)
    return out


def _assemble_releases(aug29_exhibits):
    """Compose the release-oriented array, newest first. Aug 29 keeps its rich
    page-image exhibits; a deposition release gets a transcript; every other
    ingested release gets cited passages (+ the full document when small)."""
    out = []
    for r in sorted(RELEASES, key=lambda x: x["date"], reverse=True):
        if r["slug"] == AUG29_SLUG:
            exhibits, claims = aug29_exhibits, CLAIMS
        else:
            exhibits, claims = r.get("exhibits", []), r.get("claims", [])
        item = {
            "slug": r["slug"],
            "date": r["date"],
            "dateDisplay": r["date_display"],
            "title": r["title"],
            "event": r["event"],
            "summary": r["summary"],
            "sourceUrl": r["source_url"],
            "sourcePdfUrl": r.get("source_pdf_url"),
            "kind": r["kind"],
            "section": r["section"],
            "linkOnly": r.get("link_only", False),
            "hasPageImages": r.get("has_page_images", False),
            "intro": r.get("intro"),
            "parts": r.get("parts", []),
            "exhibits": exhibits,
            "claims": claims,
            "highlights": r.get("highlights", []),
        }
        if r["kind"] == "transcript":
            item["transcript"] = _load_transcript(r["slug"])
        elif not r.get("link_only") and r["slug"] != AUG29_SLUG:
            pages_map = _load_pages_map(r["slug"])
            if pages_map:
                n = max(pages_map)
                has_cites = bool(r.get("exhibits") or r.get("highlights"))
                # Claim-less, passage-less archives show their document up to a
                # larger cap (it's the only content); otherwise the smaller cap.
                cap = FULL_DOC_MAX if (has_cites or claims) else ARCHIVE_DOC_MAX
                show_doc = n <= cap
                item["passages"] = _passages(r, pages_map, with_excerpt=not show_doc) if has_cites else []
                if show_doc:
                    item["document"] = _document(pages_map)
        out.append(item)
    return out


def build():
    os.makedirs(DATA_DIR, exist_ok=True)
    pages = _load_pages()

    # reverse map: exhibit id -> claim numbers it supports
    exhibit_to_claims = {}
    for claim in CLAIMS:
        for fact in claim["facts"]:
            for ex_id in fact["exhibits"]:
                exhibit_to_claims.setdefault(ex_id, set()).add(claim["number"])

    exhibits_out = []
    for ex in EXHIBITS:
        ex_pages = _exhibit_pages(ex, pages)
        exhibits_out.append({
            "id": ex["id"],
            "title": ex["title"],
            "kind": ex["kind"],
            "date": ex["date"],
            "release": ex["release"],
            "summary": ex["summary"],
            "pdf": f"documents/{ex['id']}.pdf",
            "pageRange": ex["pages"],
            "pages": ex_pages,
            "claims": sorted(exhibit_to_claims.get(ex["id"], [])),
            "fullText": "\n\n".join(p["text"] for p in ex_pages),
        })

    with open(os.path.join(DATA_DIR, "exhibits.json"), "w") as fh:
        json.dump({"meta": META, "exhibits": exhibits_out}, fh, indent=2, ensure_ascii=False)

    with open(os.path.join(DATA_DIR, "claims.json"), "w") as fh:
        json.dump({"meta": META, "claims": CLAIMS}, fh, indent=2, ensure_ascii=False)

    # --- search index: flat records the client tokenizes + ranks -----------------
    records = []
    for claim in CLAIMS:
        facts_text = " ".join(f["text"] for f in claim["facts"])
        records.append({
            "ref": claim["id"],
            "kind": "claim",
            "title": f"Claim {claim['number']}: {claim['headline']}",
            "subtitle": "Claim",
            "url": f"index.html#{claim['id']}",
            "text": f"{claim['headline']} {claim['body']} {facts_text}",
        })
    for ex in exhibits_out:
        records.append({
            "ref": ex["id"],
            "kind": "exhibit",
            "title": ex["title"],
            "subtitle": f"{ex['kind'].title()} · {ex['date']}",
            "url": f"exhibit.html?id={ex['id']}",
            "text": f"{ex['title']} {ex['summary']} {ex['fullText']}",
        })
    with open(os.path.join(DATA_DIR, "search-index.json"), "w") as fh:
        json.dump({"records": records}, fh, indent=2, ensure_ascii=False)

    # --- releases: the multi-release bundle the new frontend consumes -----------
    releases_out = _assemble_releases(exhibits_out)

    # --- data.js: same data as a JS global so the site works from file:// too ----
    # Legacy keys (meta/claims/exhibits/search) keep the current Aug-29 frontend
    # working unchanged while the release-oriented frontend is built on `releases`.
    bundle = {
        "site": SITE,
        "meta": META,
        "claims": CLAIMS,
        "exhibits": exhibits_out,
        "search": records,
        "releases": releases_out,
    }
    with open(os.path.join(DATA_DIR, "data.js"), "w") as fh:
        fh.write("window.__DATA__ = ")
        json.dump(bundle, fh, ensure_ascii=False)
        fh.write(";\n")

    with open(os.path.join(DATA_DIR, "releases.json"), "w") as fh:
        json.dump({"site": SITE, "releases": releases_out}, fh, indent=2, ensure_ascii=False)

    print(f"wrote exhibits.json ({len(exhibits_out)} exhibits), claims.json "
          f"({len(CLAIMS)} claims), search-index.json ({len(records)} records), "
          f"releases.json ({len(releases_out)} releases), data.js")

    # sanity: every page 1..TOTAL_PAGES covered by exactly one exhibit
    covered = {}
    for ex in EXHIBITS:
        for p in range(ex["pages"][0], ex["pages"][1] + 1):
            covered[p] = covered.get(p, 0) + 1
    missing = [p for p in range(2, TOTAL_PAGES + 1) if p not in covered]
    dupes = [p for p, c in covered.items() if c > 1]
    if missing:
        print(f"  WARNING: pages not mapped to any exhibit: {missing}")
    if dupes:
        print(f"  WARNING: pages mapped to multiple exhibits: {dupes}")


if __name__ == "__main__":
    build()
