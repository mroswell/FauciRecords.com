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
        "has_page_images": True,
        "link_only": False,
        "parts": [
            {"title": "Deposition transcript", "pages": 60,
             "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/2026.12.09_Conrad-Deposition-Transcript.pdf"},
            {"title": "Texts", "pages": 438, "link_only": True, "slug": "conrad-texts",
             "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/2026.12.09_Conrad-Texts_FINAL_FINAL_Redacted_UPDATED.pdf"},
            {"title": "Compiled Email — Part 1", "pages": 445, "link_only": True, "slug": "conrad-email-1",
             "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/2026.12.09_Conrad-Compiled-Email-FINAL_Release_Part1_Redacted.pdf"},
            {"title": "Compiled Email — Part 2", "pages": 445, "link_only": True, "slug": "conrad-email-2",
             "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/2026.12.09_Conrad-Compiled-Email-FINAL_Release_Part2_Redacted.pdf"},
            {"title": "Compiled Email — Part 3-1", "pages": 223, "link_only": True, "slug": "conrad-email-3a",
             "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/2026.12.09_Conrad-Compiled-Email-FINAL_Release_Part3_Part1.pdf"},
            {"title": "Compiled Email — Part 3-2", "pages": 222, "link_only": True, "slug": "conrad-email-3b",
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
            {"title": "Part 1 — File 01 (pp. 1–460)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State1_Part_01_pp_00001-00460.pdf", "link_only": True},
            {"title": "Part 1 — File 02 (pp. 461–920)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State1_Part_02_pp_00461-00920.pdf", "link_only": True},
            {"title": "Part 1 — File 03 (pp. 921–1,380)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State1_Part_03_pp_00921-01380.pdf", "link_only": True},
            {"title": "Part 1 — File 04 (pp. 1,381–1,840)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State1_Part_04_pp_01381-01840.pdf", "link_only": True},
            {"title": "Part 1 — File 05 (pp. 1,841–2,300)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State1_Part_05_pp_01841-02300.pdf", "link_only": True},
            {"title": "Part 1 — File 06 (pp. 2,301–2,760)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State1_Part_06_pp_02301-02760.pdf", "link_only": True},
            {"title": "Part 1 — File 07 (pp. 2,761–3,220)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State1_Part_07_pp_02761-03220.pdf", "link_only": True},
            {"title": "Part 1 — File 08 (pp. 3,221–3,680)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State1_Part_08_pp_03221-03680.pdf", "link_only": True},
            {"title": "Part 1 — File 09 (pp. 3,681–4,140)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State1_Part_09_pp_03681-04140.pdf", "link_only": True},
            {"title": "Part 1 — File 10 (pp. 4,141–4,600)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State1_Part_10_pp_04141-04600.pdf", "link_only": True},
            {"title": "Part 1 — File 11 (pp. 4,601–5,060)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State1_Part_11_pp_04601-05060.pdf", "link_only": True},
            {"title": "Part 1 — File 12 (pp. 5,061–5,520)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State1_Part_12_pp_05061-05520.pdf", "link_only": True},
            {"title": "Part 1 — File 13 (pp. 5,521–5,980)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State1_Part_13_pp_05521-05980.pdf", "link_only": True},
            {"title": "Part 1 — File 14 (pp. 5,981–6,440)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State1_Part_14_pp_05981-06440.pdf", "link_only": True},
            {"title": "Part 1 — File 15 (pp. 6,441–6,899)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State1_Part_15_pp_06441-06899.pdf", "link_only": True},
            {"title": "Part 1 — File 16 (pp. 6,900–7,358)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State1_Part_16_pp_06900-07358.pdf", "link_only": True},
            {"title": "Part 1 — File 17 (pp. 7,359–7,817)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State1_Part_17_pp_07359-07817.pdf", "link_only": True},
            {"title": "Part 1 — File 18 (pp. 7,818–8,276)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State1_Part_18_pp_07818-08276.pdf", "link_only": True},
            {"title": "Part 1 — File 19 (pp. 8,277–8,735)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State1_Part_19_pp_08277-08735.pdf", "link_only": True},
            {"title": "Part 1 — File 20 (pp. 8,736–9,194)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State1_Part_20_pp_08736-09194.pdf", "link_only": True},
            {"title": "Part 1 — File 21 (pp. 9,195–9,653)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State1_Part_21_pp_09195-09653.pdf", "link_only": True},
            {"title": "Part 2 — File 01 (pp. 1–447)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State2_Part_01_pp_00001-00447.pdf", "link_only": True},
            {"title": "Part 2 — File 02 (pp. 448–894)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State2_Part_02_pp_00448-00894.pdf", "link_only": True},
            {"title": "Part 2 — File 03 (pp. 895–1,341)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State2_Part_03_pp_00895-01341.pdf", "link_only": True},
            {"title": "Part 2 — File 04 (pp. 1,342–1,788)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State2_Part_04_pp_01342-01788.pdf", "link_only": True},
            {"title": "Part 2 — File 05 (pp. 1,789–2,235)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State2_Part_05_pp_01789-02235.pdf", "link_only": True},
            {"title": "Part 2 — File 06 (pp. 2,236–2,681)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State2_Part_06_pp_02236-02681.pdf", "link_only": True},
            {"title": "Part 2 — File 07 (pp. 2,682–3,127)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State2_Part_07_pp_02682-03127.pdf", "link_only": True},
            {"title": "Part 2 — File 08 (pp. 3,128–3,573)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State2_Part_08_pp_03128-03573.pdf", "link_only": True},
            {"title": "Part 2 — File 09 (pp. 3,574–4,019)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State2_Part_09_pp_03574-04019.pdf", "link_only": True},
            {"title": "Part 2 — File 10 (pp. 4,020–4,465)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State2_Part_10_pp_04020-04465.pdf", "link_only": True},
            {"title": "Part 2 — File 11 (pp. 4,466–4,911)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State2_Part_11_pp_04466-04911.pdf", "link_only": True},
            {"title": "Part 2 — File 12 (pp. 4,912–5,357)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State2_Part_12_pp_04912-05357.pdf", "link_only": True},
            {"title": "Part 2 — File 13 (pp. 5,358–5,803)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State2_Part_13_pp_05358-05803.pdf", "link_only": True},
            {"title": "Part 2 — File 14 (pp. 5,804–6,249)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State2_Part_14_pp_05804-06249.pdf", "link_only": True},
            {"title": "Part 2 — File 15 (pp. 6,250–6,695)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State2_Part_15_pp_06250-06695.pdf", "link_only": True},
            {"title": "Part 3 — File 01 (pp. 1–441)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State3_Part_01_pp_00001-00441.pdf", "link_only": True},
            {"title": "Part 3 — File 02 (pp. 442–882)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State3_Part_02_pp_00442-00882.pdf", "link_only": True},
            {"title": "Part 3 — File 03 (pp. 883–1,323)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State3_Part_03_pp_00883-01323.pdf", "link_only": True},
            {"title": "Part 3 — File 04 (pp. 1,324–1,764)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State3_Part_04_pp_01324-01764.pdf", "link_only": True},
            {"title": "Part 3 — File 05 (pp. 1,765–2,205)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State3_Part_05_pp_01765-02205.pdf", "link_only": True},
            {"title": "Part 3 — File 06 (pp. 2,206–2,646)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State3_Part_06_pp_02206-02646.pdf", "link_only": True},
            {"title": "Part 3 — File 07 (pp. 2,647–3,087)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State3_Part_07_pp_02647-03087.pdf", "link_only": True},
            {"title": "Part 3 — File 08 (pp. 3,088–3,528)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State3_Part_08_pp_03088-03528.pdf", "link_only": True},
            {"title": "Part 3 — File 09 (pp. 3,529–3,969)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State3_Part_09_pp_03529-03969.pdf", "link_only": True},
            {"title": "Part 3 — File 10 (pp. 3,970–4,410)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State3_Part_10_pp_03970-04410.pdf", "link_only": True},
            {"title": "Part 3 — File 11 (pp. 4,411–4,851)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State3_Part_11_pp_04411-04851.pdf", "link_only": True},
            {"title": "Part 3 — File 12 (pp. 4,852–5,292)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State3_Part_12_pp_04852-05292.pdf", "link_only": True},
            {"title": "Part 3 — File 13 (pp. 5,293–5,733)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State3_Part_13_pp_05293-05733.pdf", "link_only": True},
            {"title": "Part 3 — File 14 (pp. 5,734–6,174)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State3_Part_14_pp_05734-06174.pdf", "link_only": True},
            {"title": "Part 3 — File 15 (pp. 6,175–6,614)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State3_Part_15_pp_06175-06614.pdf", "link_only": True},
            {"title": "Part 3 — File 16 (pp. 6,615–7,054)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State3_Part_16_pp_06615-07054.pdf", "link_only": True},
            {"title": "Part 3 — File 17 (pp. 7,055–7,494)", "pdf_url": "https://www.paul.senate.gov/wp-content/uploads/2026/12/State3_Part_17_pp_07055-07494.pdf", "link_only": True},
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

    # --- Jun 5, 2026 — NIH monkeypox shipment records (continuous) ------------
    # NEUTRALIZED from the private manifest (titles/claims/labels rewritten to
    # attributed, non-advocacy wording; see neutralization notes in this commit).
    {
        "slug": "2026-06-05_nih-monkeypox-warnings",
        "date": "2026-06-05",
        "date_display": "June 5, 2026",
        "title": "NIH Monkeypox Shipments and the 2026 Smuggling Charges",
        "event": "HSGAC investigation into pathogen-shipment practices",
        "summary": (
            "Records on how NIH's Rocky Mountain Laboratories and affiliated researchers shipped and "
            "transported monkeypox and other pathogen samples, released alongside the June 2026 "
            "federal charges against two NIH virologists. The document is reproduced below from the "
            "released PDF; the claims are stated as framed in the Committee's release."
        ),
        "source_url": "https://www.paul.senate.gov/2026-06-05_final-release/",
        "source_pdf": "2026.06.05_NIH-Monkeypox-Smuggling-Warnings.pdf",
        "source_pdf_url": None,
        "kind": "continuous",
        "section": "fauci",
        "has_page_images": False,
        "link_only": False,
        "claims": [
            {
                "id": "mpox-c1", "number": 1,
                "headline": "Two NIH scientists were charged with smuggling monkeypox through Detroit airport.",
                "body": (
                    "On January 25, 2026, NIH Rocky Mountain Laboratories virologists Vincent Munster and Claude "
                    "Kwe landed at Detroit Metropolitan Airport carrying a large black plastic case that, according "
                    "to the charging documents, they told Customs officers contained only diagnostics and testing "
                    "equipment. Investigators reported finding 113 microcentrifuge tubes inside; of the 20 the FBI "
                    "tested, 17 contained deactivated monkeypox virus. On June 2, 2026, both were charged with "
                    "conspiracy to smuggle monkeypox into the United States and making false statements to federal "
                    "law enforcement."
                ),
                "facts": [
                    {"text": "Munster and Kwe were charged on June 2, 2026 with conspiracy to smuggle monkeypox into the U.S. and making false statements to federal law enforcement.", "cites": []},
                ],
            },
            {
                "id": "mpox-c2", "number": 2,
                "headline": "The Committee described the incident as part of a broader pattern, not an isolated lapse.",
                "body": (
                    "In its release, the Committee characterized the January 2026 incident as \"not an isolated "
                    "lapse, but part of a broader pattern of treating rules for moving dangerous pathogens as "
                    "negotiable, stretching back at least a decade.\""
                ),
                "facts": [
                    {"text": "The Committee's release characterized the charge as part of a broader pattern stretching back at least a decade.", "cites": []},
                ],
            },
            {
                "id": "mpox-c3", "number": 3,
                "headline": "A 2011 EcoHealth Alliance email discussed having Munster hand-carry samples on a commercial flight.",
                "body": (
                    "In a 2011 email about shipping samples from Congo to NIH's Rocky Mountain Laboratories, an "
                    "EcoHealth Alliance researcher proposed that Munster could \"hand carry\" samples in viral "
                    "transport media on dry ice during a later trip, adding: \"I think you can take up to 2kg with "
                    "you on commercial flights.\""
                ),
                "facts": [
                    {"text": "A 2011 EcoHealth Alliance email floated having Munster hand-carry Congo samples on a commercial flight, stating \"I think you can take up to 2kg with you on commercial flights.\"", "cites": ["mpox-h1"]},
                ],
            },
            {
                "id": "mpox-c4", "number": 4,
                "headline": "A 2013 NIH MERS-coronavirus shipment to the Baric lab was labeled \"diagnostic, not infectious.\"",
                "body": (
                    "In 2013, NIH moved to distribute a Jordan strain of MERS coronavirus to a group of "
                    "investigators that included Munster at Rocky Mountain Laboratories and Ralph Baric at the "
                    "University of North Carolina. The shipment sent to the Baric Lab was labeled \"diagnostic, not "
                    "infectious,\" which a colleague flagged as \"a big problem\"; the shipment also lacked an "
                    "itemized list of contents and the dangerous-goods declaration."
                ),
                "facts": [
                    {"text": "The 2013 MERS shipment to the Baric Lab was labeled \"diagnostic, not infectious\" and flagged by a colleague as \"a big problem.\"", "cites": ["mpox-h2"]},
                ],
            },
            {
                "id": "mpox-c5", "number": 5,
                "headline": "An NIH official warned Munster that an unauthorized Omicron shipment could draw press or congressional scrutiny.",
                "body": (
                    "In December 2021, Munster told colleagues he would arrange an international shipment of the "
                    "Omicron variant \"without the involvement of NIH shipping.\" An NIH official warned him in "
                    "writing that doing so risked becoming \"a Washington Post moment or congressional inquiry,\" "
                    "and noted that his facility, Rocky Mountain Laboratories, had no approved shipping procedures "
                    "on file."
                ),
                "facts": [
                    {"text": "An NIH official warned Munster in writing that a planned unauthorized Omicron shipment risked becoming \"a Washington Post moment or congressional inquiry.\"", "cites": ["mpox-h3"]},
                ],
            },
            {
                "id": "mpox-c6", "number": 6,
                "headline": "Emails indicate samples in this network had gone missing in transit before.",
                "body": (
                    "In a 2022 email exchange with the subject line \"inactivation diagnostic lysis buffers MPX,\" a "
                    "colleague asked Munster whether he had ever recovered his luggage; Munster replied, \"[n]ope, so "
                    "no Congo basin clade for now,\" indicating the lost luggage had carried Congo Basin monkeypox "
                    "material. In a separate 2022 exchange, a collaborator urged Munster to contact DARPA about "
                    "coronavirus samples; Munster replied he would, adding that a shipment had earlier been lost."
                ),
                "facts": [
                    {"text": "Munster indicated that lost luggage had contained Congo Basin monkeypox material, writing \"[n]ope, so no Congo basin clade for now.\"", "cites": ["mpox-h4"]},
                ],
            },
            {
                "id": "mpox-c7", "number": 7,
                "headline": "Researchers had returned from the Congo with monkeypox samples before the 2026 incident.",
                "body": (
                    "In April 2024, Kwe wrote that he and his colleagues had \"just returned from the Congo with DNA "
                    "from MPOX positive samples.\" A related NIH sequencing request logged 35 monkeypox virus DNA "
                    "samples derived from human patients and answered \"Yes\" when asked whether the samples "
                    "contained or were derived from a regulated \"select agent.\""
                ),
                "facts": [
                    {"text": "A 2024 NIH sequencing request logged 35 monkeypox DNA samples from the Congo, logged as derived from a regulated select agent.", "cites": ["mpox-h5"]},
                ],
            },
        ],
        "highlights": [
            {"id": "mpox-h1", "label": "2011 EcoHealth Alliance email discussing hand-carrying samples on a commercial flight", "pages": [2, 3]},
            {"id": "mpox-h2", "label": "2013 MERS shipment labeled \"diagnostic, not infectious\"", "pages": [5, 6]},
            {"id": "mpox-h3", "label": "2021 NIH warning about an unauthorized Omicron shipment", "pages": [12, 13]},
            {"id": "mpox-h4", "label": "2022 emails about lost luggage containing Congo Basin monkeypox material", "pages": [14, 15]},
            {"id": "mpox-h5", "label": "2024 NIH sequencing request for 35 monkeypox DNA samples from the Congo", "pages": [16, 18]},
        ],
        "exhibits": [],
    },

    # --- Jul 21, 2026 — Proximal Origin Slack messages, AM release (continuous)
    # NEUTRALIZED from the private manifest (narrative headlines rewritten to
    # attributed description; evidentiary quotes kept, profanity not amplified
    # in headlines/labels).
    {
        "slug": "2026-07-21_proximal-origin-slack-am",
        "date": "2026-07-21",
        "date_display": "July 21, 2026",
        "title": "Slack Messages Among the Proximal Origin Authors (Morning Release)",
        "event": "COVID-19 origins investigation",
        "summary": (
            "Internal Slack messages among the authors of the March 2020 paper \"The Proximal Origin "
            "of SARS-CoV-2,\" released by the Committee. The 2020–2021 messages discuss the authors' "
            "confidence in the paper's conclusions and their reactions to the DARPA DEFUSE proposal. "
            "The messages are reproduced below; the full set is on paul.senate.gov."
        ),
        "source_url": "https://www.paul.senate.gov/slack-drop-am/",
        "source_pdf": "2026.07.21_Proximal-Origin-Slack-AM.pdf",
        "source_pdf_url": None,
        "kind": "continuous",
        "section": "fauci",
        "has_page_images": False,
        "link_only": False,
        "claims": [
            {
                "id": "slackam-c1", "number": 1,
                "headline": "In June 2020, two authors privately exchanged bat-vs-lab origin estimates ranging up to 30% lab.",
                "body": (
                    "In June 2020 — months after the paper stated that a laboratory-based scenario was not "
                    "\"plausible\" — Andersen and Holmes exchanged private confidence estimates for a bat versus "
                    "lab origin. Andersen assessed 70/30 bat/lab; Holmes put it at 80/20, then 90/10. These private "
                    "estimates differed from the paper's published conclusion."
                ),
                "facts": [
                    {"text": "Andersen assessed 70/30 bat/lab; Holmes put it at 80/20, then 90/10 — months after the paper stated a lab origin was not plausible.", "cites": ["slackam-h1"]},
                ],
            },
            {
                "id": "slackam-c2", "number": 2,
                "headline": "Andersen expressed reduced confidence in the paper's central claims.",
                "body": (
                    "In June 2020, Andersen wrote: \"Our paper was pretty strong in saying 'there's no way', but I "
                    "have less confidence in that statement at this stage.\" After German scientists built a "
                    "reverse-genetics system for SARS-CoV-2 in under two weeks, Andersen wrote \"clearly it's not "
                    "that hard.\" He also wrote that the paper had described bat-coronavirus culturing as occurring "
                    "'all of the world' but that \"that isn't true — it has exclusively been going on at WIV.\""
                ),
                "facts": [
                    {"text": "Andersen: \"Our paper was pretty strong in saying 'there's no way', but I have less confidence in that statement at this stage.\"", "cites": ["slackam-h2"]},
                    {"text": "Andersen wrote \"clearly it's not that hard\" after a reverse-genetics system was built for SARS-CoV-2 in under two weeks.", "cites": ["slackam-h3"]},
                    {"text": "Andersen wrote that the paper's statement that bat-CoV culturing occurred 'all of the world' \"isn't true — it has exclusively been going on at WIV.\"", "cites": ["slackam-h4"]},
                ],
            },
            {
                "id": "slackam-c3", "number": 3,
                "headline": "After the DARPA DEFUSE proposal surfaced, the authors revisited the lab-origin possibility.",
                "body": (
                    "When the DEFUSE proposal surfaced in September 2021, the authors discussed its overlap with "
                    "SARS-CoV-2's furin cleavage site. Andrew Rambaut wrote: \"it really isn't beyond plausibility "
                    "that someone went ahead and tried some of this stuff. We just need to re-convince ourselves it "
                    "is coincidence.\" Andersen replied: \"that's the problem. There's a big difference between 'the "
                    "lab was working on bat CoVs' to 'the lab was modifying bat CoVs using features we see being "
                    "unique to SC2.'\""
                ),
                "facts": [
                    {"text": "Rambaut: \"it really isn't beyond plausibility that someone went ahead and tried some of this stuff. We just need to re-convince ourselves it is coincidence.\"", "cites": ["slackam-h5"]},
                    {"text": "Andersen: \"There's a big difference between 'the lab was working on bat CoVs' to 'the lab was modifying bat CoVs using features we see being unique to SC2.'\"", "cites": ["slackam-h5"]},
                ],
            },
            {
                "id": "slackam-c4", "number": 4,
                "headline": "The authors discussed the discoverability of their communications and distancing from the DEFUSE team.",
                "body": (
                    "As the authors reopened their analysis after the DEFUSE leak, they discussed whether their own "
                    "communications were discoverable. Rambaut wrote \"And stay off email,\" then \"Or carefully "
                    "curate some emails for the FOI records.\" He proposed a call to discuss strategy so that they "
                    "would not \"get associated with\" the Baric/Daszak matter. Andersen added: \"I also need to get "
                    "something back to Tony's team at NIH.\""
                ),
                "facts": [
                    {"text": "Rambaut: \"And stay off email\" then \"Or carefully curate some emails for the FOI records.\"", "cites": ["slackam-h6"]},
                    {"text": "Rambaut proposed a strategy call about not being \"associated with\" the Baric/Daszak matter.", "cites": ["slackam-h7"]},
                    {"text": "Andersen: \"I also need to get something back to Tony's team at NIH.\"", "cites": ["slackam-h7"]},
                ],
            },
        ],
        "highlights": [
            {"id": "slackam-h1", "label": "Andersen 70/30, Holmes 80/20 then 90/10 bat/lab confidence estimates (June 2020)", "pages": [7, 7]},
            {"id": "slackam-h2", "label": "Andersen: \"I have less confidence in that statement at this stage\"", "pages": [3, 3]},
            {"id": "slackam-h3", "label": "Andersen: \"clearly it's not that hard\" (reverse-genetics system built in under two weeks)", "pages": [6, 6]},
            {"id": "slackam-h4", "label": "Andersen on bat-CoV culturing: \"it has exclusively been going on at WIV\"", "pages": [5, 5]},
            {"id": "slackam-h5", "label": "Rambaut and Andersen on the DEFUSE overlap with SARS-CoV-2 features", "pages": [9, 9]},
            {"id": "slackam-h6", "label": "Rambaut: \"And stay off email\" / \"carefully curate some emails for the FOI records\"", "pages": [11, 11]},
            {"id": "slackam-h7", "label": "Rambaut: strategy call about the Baric/Daszak matter; Andersen: \"get something back to Tony's team at NIH\"", "pages": [13, 13]},
        ],
        "exhibits": [],
    },
]

# --- Backfilled releases --------------------------------------------------------
# Each release ported from the private manifest lives in its own module under
# build/backfill/<slug>.py exposing a single RELEASE dict (same schema as above,
# neutralized per build/NEUTRALIZATION_STYLE.md). They are auto-appended here so
# porting work can proceed one file at a time without editing this list.
import os as _os
import importlib.util as _ilu

_BACKFILL_DIR = _os.path.join(_os.path.dirname(__file__), "backfill")
if _os.path.isdir(_BACKFILL_DIR):
    for _f in sorted(_os.listdir(_BACKFILL_DIR)):
        if _f.endswith(".py") and not _f.startswith("_"):
            _spec = _ilu.spec_from_file_location("backfill_" + _f[:-3], _os.path.join(_BACKFILL_DIR, _f))
            _mod = _ilu.module_from_spec(_spec)
            _spec.loader.exec_module(_mod)
            if hasattr(_mod, "RELEASE"):
                RELEASES.append(_mod.RELEASE)
