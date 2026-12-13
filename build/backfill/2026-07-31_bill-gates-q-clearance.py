"""Backfill release: 2026-07-31 records on Bill Gates's DOE security clearance
and NIH correspondence.

Ported from the private manifest and neutralized per
build/NEUTRALIZATION_STYLE.md: the title, claim headlines/bodies, fact text, and
highlight labels are rewritten to attributed, non-advocacy wording. Committee
characterizations are attributed rather than asserted. Document quotations
(e.g. Collins's "going rogue" line and Fauci's note that Morens "destroyed" the
manuscript) are kept as attributed body quotes rather than placed in headlines
or labels. The confirmed DOE "Q" clearance dates are kept as factual. All ids,
page tuples, cites, slug, and source_url are preserved exactly.

This release defines highlights only (single pages within a ~1375-page PDF); it
has no exhibit page-range splits.
"""

RELEASE = {
    "slug": "2026-07-31_bill-gates-q-clearance",
    "date": "2026-07-31",
    "date_display": "July 31, 2026",
    "title": "Records on Bill Gates's DOE Security Clearance and NIH Correspondence",
    "event": "HSGAC investigation into NIH ties to the Gates Foundation",
    "summary": (
        "Records released by the Committee concerning Bill Gates and the Bill & Melinda Gates "
        "Foundation, including a Department of Energy letter on a security clearance held by Gates, "
        "correspondence between Gates and Anthony Fauci, internal NIH email on the foundation's "
        "funding of NIH components, and a DARPA briefing agenda for the foundation. The source "
        "pages are reproduced below; the claims are stated as framed in the Committee's release."
    ),
    "source_url": "https://www.paul.senate.gov/2026-07-31gates/",
    "source_pdf": "2026.07.31Gates.pdf",
    "source_pdf_url": None,
    "kind": "exhibits",
    "section": "fauci",
    "has_page_images": False,
    "link_only": False,
    "claims": [
        {
            "id": "gates-c1",
            "number": 1,
            "headline": "DOE confirmed Bill Gates held a Department of Energy \"Q\" security clearance from 2014 to 2021.",
            "body": (
                "Responding to Chairman Paul's June 23, 2026 letter, the Department of Energy confirmed that "
                "Bill Gates held a DOE \"Q\" security clearance for roughly seven years, spanning the COVID-19 "
                "pandemic. DOE wrote that Gates's \"DOE Q security clearance was reciprocally granted on "
                "June 11, 2014, and subsequently terminated on December 6, 2021.\" According to DOE, a \"Q\" "
                "security clearance permits access to Top Secret Restricted Data of the U.S. Government."
            ),
            "facts": [
                {
                    "text": (
                        "DOE confirmed Gates's Q security clearance was reciprocally granted on June 11, 2014, "
                        "and terminated on December 6, 2021."
                    ),
                    "cites": ["gates-h1"],
                }
            ],
        },
        {
            "id": "gates-c2",
            "number": 2,
            "headline": "Emails show Fauci reviewed and edited materials for Gates, with help from David Morens.",
            "body": (
                "The released correspondence shows Anthony Fauci reviewing and editing materials for Bill "
                "Gates, at times with the help of David Morens. In April 2020, Gates sent Fauci a memo titled "
                "\"Pandemic I: The First Modern Pandemic\" and requested his feedback on how Gates was thinking "
                "about the COVID pandemic. In January 2022, Gates asked Fauci to review his book \"How to "
                "Prevent the Next Pandemic\" before it was sent to the publisher. Fauci returned tracked "
                "changes and wrote: \"I gave the manuscript in close confidence to a trusted colleague who "
                "destroyed it after reading it. His name is Dr. David Morens.\""
            ),
            "facts": [
                {
                    "text": "Gates sent Fauci his \"Pandemic I: The First Modern Pandemic\" memo in April 2020 for feedback.",
                    "cites": ["gates-h2"],
                },
                {
                    "text": (
                        "Fauci returned edits on Gates's book manuscript and wrote that he had given it to "
                        "David Morens, who \"destroyed it after reading it.\""
                    ),
                    "cites": ["gates-h3"],
                },
            ],
        },
        {
            "id": "gates-c3",
            "number": 3,
            "headline": "An internal NIH review found the Gates Foundation had funded various NIH components.",
            "body": (
                "On Friday, May 25, 2018, Francis Collins emailed Fauci and senior staff: \"For reasons I "
                "can't currently explain, I need answers to the following: 1) are we giving any grants to BMGF "
                "(I assume no) 2) what are our current collaborative projects with BMGF?\" He asked for the "
                "answers by Saturday afternoon. NIH's internal review reported that the foundation had never "
                "applied for an NIH grant, but that \"BMGF has funded various components of NIH.\" That Sunday, "
                "Collins wrote again. Describing an Oval Office meeting he had been called to with no stated "
                "agenda, he reported that Gates had been promoting a universal flu vaccine directly to the "
                "President, and asked: \"Is this coordinated in some way, or is Bill going rogue?\""
            ),
            "facts": [
                {
                    "text": "NIH's internal review reported that \"BMGF has funded various components of NIH.\"",
                    "cites": ["gates-h4"],
                },
                {
                    "text": (
                        "Collins asked whether Gates's promotion of a universal flu vaccine to the President "
                        "was \"coordinated in some way, or is Bill going rogue?\""
                    ),
                    "cites": ["gates-h5"],
                },
            ],
        },
        {
            "id": "gates-c4",
            "number": 4,
            "headline": "DARPA briefed the Gates Foundation on four military biological-threat programs.",
            "body": (
                "On May 3, 2022, DARPA's Biological Technologies Office convened a ninety-minute session at "
                "agency headquarters for the foundation's Bioinovation Accelerator, covering four programs: "
                "INTERCEPT, PREEMPT, Friend or Foe, and ReVector. According to the agenda, PREEMPT's stated "
                "aim is \"targeting viruses in animals before they emerge in humans,\" and its projects include "
                "bat sampling across four countries and a transmissible Lassa vaccine \"with internal off "
                "switch,\" listed for potential deployment in Sierra Leone, Guinea, and other West African "
                "countries."
            ),
            "facts": [
                {
                    "text": (
                        "DARPA's Biological Technologies Office briefed the Gates Foundation's Bioinovation "
                        "Accelerator on INTERCEPT, PREEMPT, Friend or Foe, and ReVector on May 3, 2022."
                    ),
                    "cites": ["gates-h6"],
                },
            ],
        },
        {
            "id": "gates-c5",
            "number": 5,
            "headline": "On resigning, Collins wrote to Melinda French Gates about bringing NIH and the foundation closer together.",
            "body": (
                "On October 8, 2021, days after announcing his resignation as NIH Director, Francis Collins "
                "wrote to Melinda French Gates: \"It has been a privilege to work with the Bill and Melinda "
                "Gates Foundation over these 12 years, and I am glad to have had the chance to bring our "
                "global health efforts even closer together than ever.\""
            ),
            "facts": [
                {
                    "text": (
                        "Collins wrote to Melinda French Gates that he was \"glad to have had the chance to "
                        "bring our global health efforts even closer together than ever.\""
                    ),
                    "cites": ["gates-h7"],
                },
            ],
        },
    ],
    "highlights": [
        {
            "id": "gates-h1",
            "label": "DOE letter confirming Gates Q clearance (June 11, 2014 – December 6, 2021)",
            "pages": [3, 3],
        },
        {
            "id": "gates-h2",
            "label": "Gates emails Fauci \"Pandemic I: The First Modern Pandemic\" memo, April 2020",
            "pages": [4, 4],
        },
        {
            "id": "gates-h3",
            "label": "Fauci's reply to Gates returning edits and stating Morens destroyed the manuscript",
            "pages": [874, 874],
        },
        {
            "id": "gates-h4",
            "label": "NIH internal review: \"BMGF has funded various components of NIH\" (May 25, 2018 email chain)",
            "pages": [170, 170],
        },
        {
            "id": "gates-h5",
            "label": "Collins asks \"Is this coordinated in some way, or is Bill going rogue?\" (May 27, 2018)",
            "pages": [185, 185],
        },
        {
            "id": "gates-h6",
            "label": "DARPA BTO agenda email for May 3, 2022 BMGF briefing on INTERCEPT, PREEMPT, Friend or Foe, ReVector",
            "pages": [1366, 1366],
        },
        {
            "id": "gates-h7",
            "label": "Collins email to Melinda French Gates: \"bring our global health efforts even closer together\" (October 8, 2021)",
            "pages": [468, 468],
        },
    ],
    "exhibits": [],
}
