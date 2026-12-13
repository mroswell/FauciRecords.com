"""Backfill release: 2026-07-24 Fauci diary entries (COVID-19 origins).

Ported from the private manifest and neutralized per
build/NEUTRALIZATION_STYLE.md: title, claim headlines/bodies, fact text, and
highlight labels rewritten to attributed, non-advocacy wording. Committee
characterizations are attributed rather than asserted; diary quotations are
kept as attributed body quotes. All ids, page tuples, cites, slug, and
source_url are preserved exactly.
"""

RELEASE = {
    "slug": "2026-07-24_tonys-diary",
    "date": "2026-07-24",
    "date_display": "July 24, 2026",
    "title": "Fauci Diary Entries on COVID-19 Origins (2020–2021)",
    "event": "COVID-19 origins investigation",
    "summary": (
        "Entries from Anthony Fauci's diary, released by the Committee, spanning January 2020 "
        "through October 2021. The entries describe early calls about the origin of SARS-CoV-2, "
        "the structure of the government's origins inquiry, communications with HHS and the NSC, "
        "and the response to disclosures about EcoHealth Alliance research. The entries are "
        "reproduced below; the claims are stated as framed in the Committee's release."
    ),
    "source_url": "https://www.paul.senate.gov/readingroom/",
    "source_pdf": "2026.07.24_Tonys-Diary-Package.pdf",
    "source_pdf_url": None,
    "kind": "continuous",
    "section": "fauci",
    "has_page_images": False,
    "link_only": False,
    "claims": [
        {
            "id": "diary-c1",
            "number": 1,
            "headline": (
                "A Jan. 31, 2020 diary entry records a call discussing the furin cleavage "
                "site and the possibility of deliberate insertion."
            ),
            "body": (
                "The diary records that on Jan. 31, 2020, Jeremy Farrar patched Fauci into a call "
                "with Kristian Andersen and Eddie Holmes. According to the entry, the people on the "
                "call felt that \"the mutations around the furin cleavage site of the spike protein "
                "could not have occurred naturally\" and raised the possibility that the virus "
                "\"could have been deliberately inserted and either accidentally released or "
                "deliberately released.\""
            ),
            "facts": [
                {
                    "text": (
                        "Fauci's Jan. 31, 2020 diary entry records that Farrar, Andersen, and Holmes "
                        "believed the mutations around the furin cleavage site \"could not have "
                        "occurred naturally\" and raised the possibility of deliberate insertion."
                    ),
                    "cites": ["diary-h1"],
                }
            ],
        },
        {
            "id": "diary-c2",
            "number": 2,
            "headline": (
                "The diary records Fauci convening experts and describing a two-track "
                "structure for the origins inquiry."
            ),
            "body": (
                "After the Jan. 31 call, the diary records that Fauci proposed convening a larger "
                "expert group, called HHS officials, consulted Alex Azar, and brought in Francis "
                "Collins. The entries describe the work being split into two tracks: a security-side "
                "review through OSTP and the National Academies, and an international scientific track "
                "led by Fauci and Jeremy Farrar. The Committee's cover characterizes the entries as "
                "showing that Fauci was \"helping design\" the origins inquiry \"from the first night.\""
            ),
            "facts": [
                {
                    "text": (
                        "The Jan. 31 diary entry records Fauci suggesting they convene a larger group "
                        "of qualified evolutionary biologists and arranging calls with HHS and Azar."
                    ),
                    "cites": ["diary-h1"],
                },
                {
                    "text": (
                        "The Feb. 1 diary entry records a two-pronged approach: Kadlec pursuing a "
                        "security review through OSTP and NAS, while Fauci pursued a multinational "
                        "scientific track with Farrar."
                    ),
                    "cites": ["diary-h2"],
                },
            ],
        },
        {
            "id": "diary-c3",
            "number": 3,
            "headline": (
                "A Feb. 1, 2020 diary entry records that the conference call did not reach "
                "agreement on deliberate insertion."
            ),
            "body": (
                "Fauci's diary entry for the Feb. 1, 2020 call lists the participants — Collins, "
                "Farrar, Vallance, Andersen, Holmes, Fouchier, Drosten, Garry, and others — and "
                "records that \"there was not total agreement about the likelihood of deliberate "
                "insertion.\" According to the entry, only Fouchier and Drosten argued for natural "
                "origin; \"the rest felt that deliberate insertion was possible.\" Referencing Shi "
                "Zhengli's coronavirus work, Fauci wrote: \"we could not let this go.\""
            ),
            "facts": [
                {
                    "text": (
                        "Fauci's Feb. 1 diary entry states \"there was not total agreement about the "
                        "likelihood of deliberate insertion\" and that only Fouchier and Drosten "
                        "argued for natural origin; the rest felt deliberate insertion was possible, "
                        "and \"we could not let this go.\""
                    ),
                    "cites": ["diary-h3"],
                }
            ],
        },
        {
            "id": "diary-c4",
            "number": 4,
            "headline": (
                "A May 2021 diary entry records Fauci's disagreement with HHS over whether "
                "to respond publicly to questions about Wuhan."
            ),
            "body": (
                "The diary records a May 2021 \"long and difficult conversation\" with HHS "
                "public-affairs officials who resisted an NIH website statement, proactive talking "
                "points, and direct responses to congressional inquiries about Wuhan. Fauci wrote "
                "that failing to respond \"will look like we're covering things up.\" According to "
                "the entry, the HHS officials argued against answering congressional letters — a "
                "position Fauci called \"completely ridiculous.\""
            ),
            "facts": [
                {
                    "text": (
                        "Fauci's May 2021 diary entry records that HHS declined to allow proactive "
                        "NIH talking points on the Wuhan gain-of-function issue and that Fauci wrote "
                        "this silence \"will look like we're covering things up.\""
                    ),
                    "cites": ["diary-h4"],
                }
            ],
        },
        {
            "id": "diary-c5",
            "number": 5,
            "headline": (
                "A July 7, 2021 diary entry records a SCIF meeting with NSC officials in "
                "which Fauci disagreed with the FBI's lab-leak assessment."
            ),
            "body": (
                "The diary records that on July 7, 2021, Fauci met Beth Cameron and NSC senior "
                "director Maher Bitar inside the EEOB SCIF. The entry states that \"the FBI has no "
                "idea what they're talking about since they are convinced that the origin of COVID-19 "
                "is from a laboratory leak.\" According to the entry, Fauci urged the NSC officials to "
                "work closely with Kristian Andersen, Eddie Holmes, Bob Garry, and Andy Rambaut."
            ),
            "facts": [
                {
                    "text": (
                        "Fauci's July 7, 2021 diary entry records his SCIF meeting with Beth Cameron "
                        "and Maher Bitar, his assessment that \"the FBI has no idea what they're "
                        "talking about,\" and his recommendation that NSC work with Andersen, Holmes, "
                        "Garry, and Rambaut."
                    ),
                    "cites": ["diary-h5"],
                }
            ],
        },
        {
            "id": "diary-c6",
            "number": 6,
            "headline": (
                "An October 2021 diary entry records Fauci maintaining that the EcoHealth "
                "research was not gain-of-function \"by our definition.\""
            ),
            "body": (
                "After NIH Principal Deputy Director Lawrence Tabak sent a letter to Congress "
                "disclosing that EcoHealth mice had shown increased viral growth and sicker outcomes, "
                "the diary records the reaction that followed. Fauci acknowledged the findings but "
                "wrote that \"by our definition, it was not gain of function.\" The Committee's cover "
                "characterizes this formulation as shifting the argument to who controlled the "
                "definition of the terms."
            ),
            "facts": [
                {
                    "text": (
                        "Fauci's October 2021 diary entry records that after the Tabak letter "
                        "disclosed EcoHealth data showing sicker mice, Fauci maintained \"by our "
                        "definition, it was not gain of function.\""
                    ),
                    "cites": ["diary-h6"],
                }
            ],
        },
    ],
    "highlights": [
        {
            "id": "diary-h1",
            "label": (
                "Jan. 31, 2020 diary entry: furin cleavage site, deliberate insertion, "
                "Farrar/Andersen/Holmes call"
            ),
            "pages": [13, 13],
        },
        {
            "id": "diary-h2",
            "label": (
                "Feb. 1, 2020 diary entry: two-track response structure (OSTP/NAS security "
                "track + Fauci/Farrar international track)"
            ),
            "pages": [14, 14],
        },
        {
            "id": "diary-h3",
            "label": (
                "Feb. 1, 2020 diary entry: participant list, disagreement on deliberate "
                "insertion, \"we could not let this go\""
            ),
            "pages": [14, 14],
        },
        {
            "id": "diary-h4",
            "label": (
                "May 2021 diary entry: HHS resists NIH statement; Fauci writes silence "
                "\"will look like we're covering things up\""
            ),
            "pages": [741, 741],
        },
        {
            "id": "diary-h5",
            "label": (
                "July 7, 2021 diary entry: SCIF meeting with Beth Cameron and Maher Bitar; "
                "FBI assessment; recommendation to work with Andersen, Holmes, Garry, Rambaut"
            ),
            "pages": [805, 805],
        },
        {
            "id": "diary-h6",
            "label": (
                "October 2021 diary entry: EcoHealth sicker-mice disclosure; Fauci's \"by our "
                "definition, it was not gain of function\""
            ),
            "pages": [907, 907],
        },
    ],
    "exhibits": [],
}
