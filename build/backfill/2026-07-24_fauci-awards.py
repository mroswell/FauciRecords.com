"""Backfill release: 2026-07-24 records on Dr. Fauci's outside awards and prize money.

Ported from the private manifest and neutralized per
build/NEUTRALIZATION_STYLE.md: the title, claim headlines/bodies, fact text, and
highlight labels are rewritten from advocacy framing ("side hustle," "pocketed,"
"team win," "hoping to collect," "advocates, not neutral gatekeepers") to
attributed, non-advocacy wording. Direct document quotes are kept as evidence
(attributed in the body, never amplified in headlines/labels). All ids, page
tuples, cites, slug, source_url, and source_pdf are preserved exactly.

The private dict declares kind "exhibits" but defines only a highlights list, so
no source PDF is copied into this archive.
"""

RELEASE = {
    "slug": "2026-07-24_fauci-awards",
    "date": "2026-07-24",
    "date_display": "July 24, 2026",
    "title": "Records on Dr. Fauci's Outside Awards and Prize Money",
    "event": "HSGAC Fauci records investigation",
    "summary": (
        "Internal NIH emails and related correspondence released by the Committee concerning "
        "awards and prizes for which Dr. Anthony Fauci was nominated or which he received in "
        "2018-2022, including the $900,000 Dan David Award from a foundation affiliated with Tel "
        "Aviv University. The records address the ethics review of the prize, how nominations were "
        "assembled, and staff communications about the award. The records are reproduced below; "
        "the claims are stated as framed in the Committee's release."
    ),
    "source_url": "https://www.paul.senate.gov/readingroom/",
    "source_pdf": "7.24.2026_Fauci-Awards_FINAL_REDACTED.pdf",
    "source_pdf_url": None,
    "kind": "exhibits",
    "section": "fauci",
    "has_page_images": False,
    "link_only": False,
    "claims": [
        {
            "id": "awards-c1",
            "number": 1,
            "headline": "NIH's Principal Deputy Director assisted in processing a $900,000 prize for Dr. Fauci.",
            "body": (
                "According to records released by the Committee, in early 2021 NIH Principal Deputy "
                "Director Dr. Lawrence Tabak was tracking at least eight awards for Dr. Fauci at the "
                "same time, telling him his goal was \"to support you in the strongest possible way\" "
                "and outlining how the prize money could be cleared. The largest was the $900,000 Dan "
                "David Award from a foundation affiliated with Tel Aviv University."
            ),
            "facts": [
                {
                    "text": "Dr. Tabak told Fauci his goal was \"to support you in the strongest possible way\" while tracking multiple awards.",
                    "cites": ["awards-h1"]
                },
                {
                    "text": "The Dan David Award from a foundation affiliated with Tel Aviv University was worth $900,000.",
                    "cites": ["awards-h2"]
                }
            ]
        },
        {
            "id": "awards-c2",
            "number": 2,
            "headline": "NIH leadership and ethics staff advanced Dr. Fauci's prize case through multiple review levels.",
            "body": (
                "The records show Dr. Tabak and NIH's ethics lawyers took Dr. Fauci's case up two "
                "levels, to HHS counsel and the independent Office of Government Ethics, to seek "
                "approval for the prize money, and drafted an escalation to the HHS Chief of Staff "
                "that referred to Fauci's \"visibility.\" After NIH ethics officers advised that Dr. "
                "Fauci could not accept an award, Dr. Tabak told NIH Director Dr. Francis Collins, "
                "\"We went all out, and failed.\" An NIH ethics official, Holli Jaffe, offered to "
                "\"take the bullet\" and relay the decision to Fauci, and noted the ethics counsel had "
                "been given \"very specific orders\" she felt she could not deviate from."
            ),
            "facts": [
                {
                    "text": "Dr. Tabak told Dr. Collins, \"We went all out, and failed\" after ethics officers advised Fauci could not accept an award.",
                    "cites": ["awards-h3"]
                },
                {
                    "text": "NIH ethics official Holli Jaffe offered to \"take the bullet\" and noted counsel had been given \"very specific orders.\"",
                    "cites": ["awards-h4"]
                }
            ]
        },
        {
            "id": "awards-c3",
            "number": 3,
            "headline": "Dr. Fauci told the foundation he would accept the prize before the ethics review concluded.",
            "body": (
                "On January 30, 2021, more than two months before he received clearance from counsel, "
                "Dr. Fauci wrote, \"I told them (the Dan David Foundation) that I will accept the "
                "award,\" citing a 2011 prior review and an assurance from \"the Israeli person\" that "
                "nothing had changed."
            ),
            "facts": [
                {
                    "text": "Fauci wrote on January 30, 2021: \"I told them that I will accept the award,\" before the ethics review concluded.",
                    "cites": ["awards-h5"]
                }
            ]
        },
        {
            "id": "awards-c4",
            "number": 4,
            "headline": "Dr. Fauci asked his accountant how the prize would affect his taxes.",
            "body": (
                "In a March 2021 letter to his personal accountant, Dr. Fauci wrote that he would "
                "receive the Dan David Prize from Israel in May of that year, asking, \"do we need to "
                "figure this in my estimated taxes for 2021?\" By that point he had already told the "
                "foundation he would accept the award."
            ),
            "facts": [
                {
                    "text": "Fauci asked his personal accountant: \"do we need to figure this in my estimated taxes for 2021?\"",
                    "cites": ["awards-h6"]
                }
            ]
        },
        {
            "id": "awards-c5",
            "number": 5,
            "headline": "Records indicate Dr. Fauci supplied nomination material that other scientists submitted under their names.",
            "body": (
                "The records show Dr. Fauci provided the material and colleagues submitted it under "
                "their names. In 2018, recruiting Duke University's Dr. Barton Haynes, Dr. Fauci "
                "wrote, \"As usual, I will supply all of the material.\" His office coordinated a "
                "similar process for the 2022 John J. Carty Award for the Advancement of Science, with "
                "NIAID staff working to line up outside scientists to nominate him and Dr. Fauci's "
                "deputy suggesting names, and for the 2020 Dan David nomination, which his chief of "
                "staff, Dr. Greg Folkers, drafted and Dr. Fauci helped write."
            ),
            "facts": [
                {
                    "text": "Fauci wrote to Dr. Barton Haynes in 2018: \"As usual, I will supply all of the material.\"",
                    "cites": ["awards-h7"]
                },
                {
                    "text": "NIAID staff coordinated outside nominations for the 2022 John J. Carty Award for the Advancement of Science.",
                    "cites": ["awards-h8"]
                }
            ]
        },
        {
            "id": "awards-c6",
            "number": 6,
            "headline": "Records show nominations exchanged among scientists who were candidates for the same prizes.",
            "body": (
                "The records show Dr. Fauci nominated others for a prize he later received, telling "
                "Dr. Haynes, \"I nominated Zeke Emanuel... last year and he won.\" After Dr. Charles "
                "Dinarello nominated Dr. Fauci for the $900,000 Dan David Award, Dr. Dinarello asked "
                "Dr. Fauci to nominate him for the Shaw Prize, another award in the seven figures, and "
                "Dr. Fauci agreed."
            ),
            "facts": [
                {
                    "text": "Fauci told Dr. Haynes: \"I nominated Zeke Emanuel... last year and he won.\"",
                    "cites": ["awards-h9"]
                },
                {
                    "text": "After Dinarello nominated Fauci for the Dan David Award, Dinarello asked Fauci to nominate him for the Shaw Prize.",
                    "cites": ["awards-h10"]
                }
            ]
        },
        {
            "id": "awards-c7",
            "number": 7,
            "headline": "Staff emails commented on the prize approval, and a second NIH scientist received a Dan David Prize the same year.",
            "body": (
                "When the approval came through, Fauci's assistant wrote, \"Congratulations....you're "
                "rich!\" and his chief of staff, Dr. Greg Folkers, wrote, \"I want my 15%.\" The prize "
                "money was wired that May, with Fauci's passport and banking details provided by NIH "
                "staff on government email. In the same round, NIH National Cancer Institute's Dr. "
                "Steven Rosenberg also received a Dan David Prize, so two NIH scientists each received "
                "roughly $900,000 from the same foreign institution that year."
            ),
            "facts": [
                {
                    "text": "Fauci's assistant wrote \"Congratulations....you're rich!\" when prize approval came through.",
                    "cites": ["awards-h11"]
                },
                {
                    "text": "Dr. Greg Folkers wrote \"I want my 15%\" in response to the approval.",
                    "cites": ["awards-h12"]
                },
                {
                    "text": "NIH staff provided Fauci's passport and banking details on government email to wire the prize money.",
                    "cites": ["awards-h13"]
                }
            ]
        }
    ],
    "highlights": [
        {
            "id": "awards-h1",
            "label": "Tabak email: \"support you in the strongest possible way\"",
            "pages": [18, 21]
        },
        {
            "id": "awards-h2",
            "label": "Dan David Award — $900,000 from Tel Aviv University foundation",
            "pages": [5, 14]
        },
        {
            "id": "awards-h3",
            "label": "Tabak to Collins: \"We went all out, and failed\"",
            "pages": [48, 48]
        },
        {
            "id": "awards-h4",
            "label": "Jaffe offers to \"take the bullet\"; \"very specific orders\"",
            "pages": [16, 16]
        },
        {
            "id": "awards-h5",
            "label": "Fauci: \"I told them that I will accept the award\" — Jan 30, 2021",
            "pages": [18, 20]
        },
        {
            "id": "awards-h6",
            "label": "Fauci letter to accountant about estimated taxes for 2021",
            "pages": [68, 68]
        },
        {
            "id": "awards-h7",
            "label": "Fauci to Haynes: \"As usual, I will supply all of the material\"",
            "pages": [2, 5]
        },
        {
            "id": "awards-h8",
            "label": "NIAID staff coordinating Carty Award nomination",
            "pages": [133, 134]
        },
        {
            "id": "awards-h9",
            "label": "Fauci: \"I nominated Zeke Emanuel... last year and he won\"",
            "pages": [7, 7]
        },
        {
            "id": "awards-h10",
            "label": "Dinarello asks Fauci to nominate him for the Shaw Prize",
            "pages": [130, 132]
        },
        {
            "id": "awards-h11",
            "label": "Fauci's assistant: \"Congratulations....you're rich!\"",
            "pages": [120, 122]
        },
        {
            "id": "awards-h12",
            "label": "Folkers: \"I want my 15%\"",
            "pages": [121, 121]
        },
        {
            "id": "awards-h13",
            "label": "NIH staff provide Fauci's passport and banking details on government email",
            "pages": [54, 54]
        }
    ],
}
