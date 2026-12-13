"""Backfill release: 2026-07-20 CBP / Daszak-network pathogen-shipment records.

Ported from the private manifest and neutralized per
build/NEUTRALIZATION_STYLE.md: title, claim headlines/bodies, fact text, and
highlight labels rewritten to attributed, non-advocacy wording. All ids, page
tuples, cites, slug, and source_url are preserved exactly.
"""

RELEASE = {
    "slug": "2026-07-20_cbp-daszak",
    "date": "2026-07-20",
    "date_display": "July 20, 2026",
    "title": "CBP Records on Undeclared Biological Materials and University Research Collaborations",
    "event": "HSGAC pathogen-shipment investigation",
    "summary": (
        "Customs and Border Protection records and related research correspondence released by "
        "the Committee, describing the 2018 interception of undeclared vials at Detroit "
        "Metropolitan Airport, emails among university and Wuhan Institute of Virology researchers "
        "about transporting antibodies and coronavirus samples, and a 2021 secondary stop of the "
        "same traveler. The records are reproduced below; the claims are stated as framed in the "
        "Committee's release."
    ),
    "source_url": "https://www.paul.senate.gov/final-cbp-release-package/",
    "source_pdf": "FINAL-CBP-Release-Package.pdf",
    "source_pdf_url": None,
    "kind": "exhibits",
    "section": "fauci",
    "has_page_images": False,
    "link_only": False,
    "claims": [
        {
            "id": "cbp-c1",
            "number": 1,
            "headline": "An email shows WIV's Zhengli Shi asking a U.S. researcher to have a student carry antibodies to China.",
            "body": (
                "According to records released by the Committee, WIV Senior Scientist Zhengli Shi "
                "emailed University of Minnesota virologist Fang Li in April 2018, asking Li to receive "
                "monoclonal antibodies (mAbs) that a student, Chuming Luo, would then take \"brought "
                "back to China\" for SARS-related coronavirus testing. Li declined, writing: "
                "\"I don't think it is a good idea to let Chuming take antibodies with him. Given the "
                "current tension between USA and China, this can put Chuming under risks.\""
            ),
            "facts": [
                {
                    "text": "Shi asked Li to have a student transport mAbs from the U.S. to China for SARS-related coronavirus testing.",
                    "cites": ["cbp-h1"]
                },
                {
                    "text": "Li declined, citing U.S.-China tensions, and suggested another scientist ship the antibodies.",
                    "cites": ["cbp-h2"]
                }
            ]
        },
        {
            "id": "cbp-c2",
            "number": 2,
            "headline": "An email shows a student in Fang Li's lab arranging a shipment of live PEDV coronavirus to Ralph Baric.",
            "body": (
                "In October 2018, Qibin Geng, a PhD student in Fang Li's lab, emailed UNC "
                "coronavirus researcher Ralph Baric to arrange shipping of live PEDV (porcine epidemic "
                "diarrhea virus, a swine coronavirus) along with pAPN protein, writing: \"I am going to "
                "send you the pAPN protein and PEDV live virus to test whether pAPN protein could inhibit "
                "live PEDV's entry.\" The email included an SOP for PEDV expansion and was copied to Fang Li."
            ),
            "facts": [
                {
                    "text": "Geng emailed Baric on October 25, 2018 requesting a shipping address for PEDV live virus and pAPN protein.",
                    "cites": ["cbp-h3"]
                }
            ]
        },
        {
            "id": "cbp-c3",
            "number": 3,
            "headline": "CBP records describe the interception of three undeclared vials linked to a Chinese military-affiliated institute.",
            "body": (
                "On November 28, 2018, U.S. Customs and Border Protection officers at Detroit Metropolitan "
                "Airport stopped an inbound traveler—identified as Courier 1—carrying three vials concealed "
                "in paper towel and wax film that were not declared. According to the records, the courier "
                "stated the vials were supplied by Yusen Zhou, an official at the People's Liberation "
                "Army-affiliated Beijing Institute of Biotechnology (part of China's Academy of Military "
                "Medical Sciences, AMMS), and were intended for Fang Li. A joint DHS/FBI laboratory (the "
                "National Bioforensic Analysis Center) later reported the vials contained \"a partial "
                "immunoglobulin heavy chain precursor mRNA and a partial porcine epidemic diarrhea virus "
                "(PEDV) spike protein.\""
            ),
            "facts": [
                {
                    "text": "CBP officers at Detroit Metropolitan Airport on November 28, 2018 found three undeclared vials concealed in paper towel and wax film.",
                    "cites": ["cbp-h4"]
                },
                {
                    "text": "DHS/FBI NBFAC testing reported the vials contained precursor mRNA and PEDV spike-protein material.",
                    "cites": ["cbp-h5"]
                }
            ]
        },
        {
            "id": "cbp-c4",
            "number": 4,
            "headline": "An intelligence report described PLA affiliations among Fang Li's collaborators and an undisclosed military-affiliated degree.",
            "body": (
                "The CBP/HSI intelligence report stated that some of Fang Li's research fellows and "
                "collaborators had connections to the People's Liberation Army (PLA) of China and the "
                "Thousand Talents Program. According to the report, PhD student Qibin Geng held a "
                "bachelor's degree from Southern Medical University (formerly the First Military Medical "
                "University of China), a PLA-affiliated institution, but \"did not disclose military "
                "service or affiliation on any visa application.\" Repeat collaborators on Li's "
                "coronavirus publications included Yusen Zhou, Lanying Du, Shibo Jiang, and Zhengli Shi."
            ),
            "facts": [
                {
                    "text": "The report stated Geng's bachelor's degree was from a PLA-affiliated university and that he did not disclose military affiliation on any visa application.",
                    "cites": ["cbp-h6"]
                },
                {
                    "text": "The intelligence report noted that Fang Li's collaborators included Yusen Zhou of the PLA's AMMS.",
                    "cites": ["cbp-h6"]
                }
            ]
        },
        {
            "id": "cbp-c5",
            "number": 5,
            "headline": "CBP records describe a 2021 secondary stop of the same traveler with 132 undeclared vials and another person's laptop.",
            "body": (
                "In June 2021, Courier 1 was stopped again at a U.S. airport, this time as an outbound "
                "passenger destined for Shanghai. According to the records, CBP found 132 undeclared vials "
                "in his checked luggage that were identified as likely containing Drosophila sp. (fruit "
                "fly) eggs, larvae, or adults—organisms commonly used in biological research. The courier "
                "also carried a laptop issued by a U.S. research institution to another person, and "
                "provided that person's username and password. When questioned, the courier acknowledged "
                "the prior November 2018 stop and stated he had not declared the vials because he \"was "
                "not sure he was allowed to transport through the border.\""
            ),
            "facts": [
                {
                    "text": "132 vials identified as likely Drosophila sp. chambers were found in the courier's checked luggage on an outbound flight to China in June 2021.",
                    "cites": ["cbp-h7"]
                },
                {
                    "text": "The courier was carrying a laptop issued to another person by a U.S. research institution, along with that person's login credentials.",
                    "cites": ["cbp-h8"]
                }
            ]
        },
    ],
    "highlights": [
        {
            "id": "cbp-h1",
            "label": "Shi email to Li requesting antibody transport to China via student (April 22, 2018)",
            "pages": [3, 3]
        },
        {
            "id": "cbp-h2",
            "label": "Li reply declining antibody transport, citing U.S.-China tensions (April 23, 2018)",
            "pages": [2, 2]
        },
        {
            "id": "cbp-h3",
            "label": "Geng email to Baric arranging PEDV live virus shipment (October 25, 2018)",
            "pages": [4, 4]
        },
        {
            "id": "cbp-h4",
            "label": "CBP intelligence report: November 28, 2018 interception of three undeclared vials at Detroit Metro Airport",
            "pages": [10, 10]
        },
        {
            "id": "cbp-h5",
            "label": "DHS/FBI NBFAC laboratory finding: vials contained precursor mRNA and PEDV spike-protein material",
            "pages": [10, 11]
        },
        {
            "id": "cbp-h6",
            "label": "Intelligence report: Geng's PLA-affiliated degree and undisclosed military affiliation; collaborators including Yusen Zhou of AMMS",
            "pages": [11, 11]
        },
        {
            "id": "cbp-h7",
            "label": "CBP report: 132 undeclared vials (likely Drosophila sp.) intercepted on outbound courier, June 2021",
            "pages": [38, 38]
        },
        {
            "id": "cbp-h8",
            "label": "CBP interview: courier carrying laptop issued to another person with that person's login credentials",
            "pages": [39, 39]
        },
    ],
    "exhibits": [],
}
