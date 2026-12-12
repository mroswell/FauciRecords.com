"""Unified release manifest — every Rand Paul document release, newest first.

Each entry groups the documents (and, where present, the claims) from ONE
paul.senate.gov release. This is the single source of truth for release-level
metadata; the Aug 29 package's exhibits and five claims continue to live in
`manifest.py` and are referenced here so that work (and its OCR corrections)
stays intact.

Editorial stance is neutral (see CLAUDE.md): `summary` fields describe what a
release contains without characterizing it; `claims` are quoted/attributed to
the release, never asserted in the site's own voice.

Release fields
--------------
slug            stable id; also the text/<slug>/ OCR dir and release.html?id=
date            ISO date (used for newest-first sorting)
date_display    human date shown on the page
title           release title as published
event           the hearing/investigation it belongs to (short)
summary         neutral one-paragraph description
source_url      the paul.senate.gov permalink for the release (verified live)
source_pdf      local source filename under sources/ (git-ignored); None if link-only
source_pdf_url  direct PDF URL on paul.senate.gov (for "view original")
kind            "exhibits" | "continuous" | "transcript"
section         "fauci" | "censorship"
has_page_images render page scans (small docs / cited pages only)
link_only       True = metadata + links only; no OCR/search ingestion
intro           optional longer lede shown on the release page
parts           optional list for multi-part releases: {title, pdf_url, pages, bytes, link_only}
exhibits        list (see manifest.py Exhibit shape) — for kind="exhibits"
claims          list (see manifest.py Claim shape)
highlights      list {id, label, pages, note} — for continuous/transcript
"""
from manifest import META as AUG29_META, EXHIBITS as AUG29_EXHIBITS, CLAIMS as AUG29_CLAIMS

# Site-wide chrome (was manifest.META; generalized beyond the single hearing).
SITE = {
    "title": "The Fauci Records",
    "subtitle": "Primary-source documents released by Chairman Rand Paul, M.D.",
    "committee": "U.S. Senate Committee on Homeland Security and Governmental Affairs",
    "intro": (
        "A neutral archive of the primary-source documents Chairman Rand Paul has released "
        "from his oversight investigations. Releases are listed newest first; each links to "
        "its original source on paul.senate.gov."
    ),
}

# ---------------------------------------------------------------------------
# Releases, NEWEST FIRST. Phase 1 populates Aug 29 (full), the two censorship
# releases (link-only), and — once ingested — the Conrad deposition. The other
# ~18 Fauci releases are backfilled in Phase 2.
# ---------------------------------------------------------------------------
RELEASES = [
    # --- Dec 9, 2026 — Patricia Conrad deposition (transcript + 5 more parts) --
    # Six PDFs. The deposition transcript is ingested and rendered with page+line
    # numbers; the texts and four email volumes (two are 172/187 MB, over the
    # Pages limit) are linked to their originals on paul.senate.gov.
    {
        "slug": "2026-12-09_conrad-deposition",
        "date": "2026-12-09",
        "date_display": "December 9, 2026",
        "title": "Deposition of Patricia Conrad, Dr. Fauci's Special Assistant",
        "event": "HSGAC deposition, September 2026",
        "summary": (
            "The transcribed HSGAC deposition of Patricia Conrad, a longtime special assistant to "
            "Dr. Anthony Fauci, together with her texts and emails. The deposition transcript is "
            "reproduced below with its original page and line numbers; the texts and four compiled "
            "email volumes are linked to their originals on paul.senate.gov."
        ),
        "source_url": "https://www.paul.senate.gov/2026-12-09_conrad-deposition-transcript/",
        "source_pdf": "2026.12.09_Conrad-Deposition-Transcript.pdf",
        "source_pdf_url": (
            "https://www.paul.senate.gov/wp-content/uploads/2026/12/"
            "2026.12.09_Conrad-Deposition-Transcript.pdf"
        ),
        "kind": "transcript",
        "section": "fauci",
        "has_page_images": False,
        "link_only": False,
        "parts": [
            {"title": "Deposition transcript", "pages": 60,
             "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/2026.12.09_Conrad-Deposition-Transcript.pdf"},
            {"title": "Texts", "pages": 438, "link_only": True,
             "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/2026.12.09_Conrad-Texts_FINAL_FINAL_Redacted_UPDATED.pdf"},
            {"title": "Compiled Email — Part 1", "pages": 445, "link_only": True,
             "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/2026.12.09_Conrad-Compiled-Email-FINAL_Release_Part1_Redacted.pdf"},
            {"title": "Compiled Email — Part 2", "pages": 445, "link_only": True,
             "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/2026.12.09_Conrad-Compiled-Email-FINAL_Release_Part2_Redacted.pdf"},
            {"title": "Compiled Email — Part 3-1", "pages": 223, "link_only": True,
             "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/2026.12.09_Conrad-Compiled-Email-FINAL_Release_Part3_Part1.pdf"},
            {"title": "Compiled Email — Part 3-2", "pages": 222, "link_only": True,
             "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/2026.12.09_Conrad-Compiled-Email-FINAL_Release_Part3_Part2_Redacted.pdf"},
        ],
        "exhibits": [],
        "claims": [],
        "highlights": [],
    },

    # --- Aug 29, 2026 — Final Hearing Package (ported from manifest.py) --------
    {
        "slug": "2026-08-29_final-hearing-package",
        "date": "2026-08-29",
        "date_display": "August 29, 2026",
        "title": "Additional Documents Entered into the Record",
        "event": "July 29, 2026 HSGAC hearing, “Testimony of Anthony Fauci”",
        "summary": (
            "Documents the Committee entered into the record in connection with the July 29, "
            "2026 hearing. The package is split into the individual exhibits below; each exhibit "
            "links to its page scan, transcript, and a downloadable PDF."
        ),
        "source_url": "https://www.paul.senate.gov/2026-08-29_final-hearing-document-release-package/",
        "source_pdf": "2026.08.29_Final-Hearing-Document-Release-Package.pdf",
        "source_pdf_url": (
            "https://www.paul.senate.gov/wp-content/uploads/2026/08/"
            "2026.08.29_Final-Hearing-Document-Release-Package.pdf"
        ),
        "kind": "exhibits",
        "section": "fauci",
        "has_page_images": True,
        "link_only": False,
        "intro": AUG29_META["intro"],
        "exhibits": AUG29_EXHIBITS,
        "claims": AUG29_CLAIMS,
        "highlights": [],
    },

    # --- Dec 3, 2026 — State Dept / GEC censorship records (LINK-ONLY) ---------
    # Separate censorship investigation, not the Fauci/COVID-origins one. 53 PDFs
    # across three parts (~23,000 pages); files are 65–185 MB each. Listed and
    # linked here, not ingested. The full per-file link list is scraped in a
    # follow-up (see Phase-1 task); the three parts are summarized below.
    {
        "slug": "2026-12-03_state-dept-gec-censorship",
        "date": "2026-12-03",
        "date_display": "December 3, 2026",
        "title": "State Department Records from Chairman Paul's Censorship Investigation",
        "event": "HSGAC censorship investigation",
        "summary": (
            "State Department records produced to the Committee, including Global Engagement "
            "Center materials on the monitoring and flagging of online speech. Released as 53 "
            "PDF files across three parts (roughly 23,000 pages). This release belongs to a "
            "separate censorship investigation; the documents are linked to their originals on "
            "paul.senate.gov rather than reproduced here."
        ),
        "source_url": "https://www.paul.senate.gov/readingroom/",
        "source_pdf": None,
        "source_pdf_url": None,
        "kind": "continuous",
        "section": "censorship",
        "has_page_images": False,
        "link_only": True,
        "parts": [
            {"title": "Part 1 (State1 — 21 files, pp. 1–9,653)", "pdf_url": None, "pages": 9653, "link_only": True},
            {"title": "Part 2 (State2 — 15 files, pp. 1–6,695)", "pdf_url": None, "pages": 6695, "link_only": True},
            {"title": "Part 3 (State3 — 17 files, pp. 1–7,494)", "pdf_url": None, "pages": 7494, "link_only": True},
        ],
        "exhibits": [],
        "claims": [],
        "highlights": [],
    },

    # --- Dec 1, 2026 — "Panic at the Disinformation Bureau" (LINK-ONLY) --------
    {
        "slug": "2026-12-01_panic-at-disinfo-bureau",
        "date": "2026-12-01",
        "date_display": "December 1, 2026",
        "title": "Panic at the “Disinformation” Bureau",
        "event": "HSGAC censorship investigation",
        "summary": (
            "A 66-page package of State Department records concerning the Global Engagement "
            "Center's monitoring and reporting activities. Part of the same censorship "
            "investigation; linked to the original on paul.senate.gov rather than reproduced here."
        ),
        "source_url": "https://www.paul.senate.gov/2026-11-30_updated_panic-at-disinfo-board-package/",
        "source_pdf": None,
        "source_pdf_url": (
            "https://www.paul.senate.gov/wp-content/uploads/2026/12/"
            "2026.11.30_Updated_Panic-at-Disinfo-Board-Package.pdf"
        ),
        "kind": "continuous",
        "section": "censorship",
        "has_page_images": False,
        "link_only": True,
        "exhibits": [],
        "claims": [],
        "highlights": [],
    },
]
