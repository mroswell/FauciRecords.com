# Neutralization style guide (backfill porting)

The private site (`~/Projects/fauci-investigation/build/manifest.py`) editorializes.
This archive is **neutral** (see `CLAUDE.md`). When porting a release, rewrite its
title, claims, and highlight/exhibit labels to the calibration below. The user
approved this calibration on the monkeypox and Slack-AM releases.

## Rules
1. **Attribute charges and characterizations; don't assert them.** "charged with
   smuggling" (not "smuggled"); "the Committee described X as…" (not "X is…").
   Someone *charged* is not *proven guilty* — say "charged with."
2. **Keep evidentiary quotes.** Direct quotes from the documents are evidence and
   stay (attributed). But **do not amplify profanity or gloss in headlines or
   labels** — keep profanity only inside a body quote where it is the actual
   evidence, never in a headline/label.
3. **Drop advocacy adjectives and narrative framing.** Remove words like
   "incorrectly," "national scandal," "years of warnings," "privately doubted,"
   "conceded," "triggered alarm," "shielded," "hid" (use "removed"/"withheld"),
   "side hustle," "derangement." Prefer plain description.
4. **Headlines are descriptive, not conclusions.** State what the document shows,
   not what it proves.
5. **Preserve all facts, dates, names, figures, ids, and page ranges exactly.**
   Never change an id, slug, or page tuple — those drive links/splits.
6. **Summaries** are one neutral paragraph describing what the release contains +
   that claims are "as stated in the Committee's release."

## Before → after examples (approved)
- Title: "Years of Warnings Before NIH Monkeypox Smuggling Attempt" →
  "NIH Monkeypox Shipments and the 2026 Smuggling Charges"
- Claim: "Charges Filed After NIH Scientists **Smuggled** Monkeypox…" →
  "Two NIH scientists were **charged with** smuggling monkeypox…"
- Claim: "Kristian Andersen **Conceded** the Paper's Central Arguments Were Failing" →
  "Andersen **expressed reduced confidence** in the paper's central claims."
- Claim: "Officials Warned Munster Improper Shipments Could Become a **National Scandal**" →
  "An NIH official warned Munster that an unauthorized shipment could **draw press or congressional scrutiny**."
- Label: `... "numbnuts lost the first shipment"` → drop the amplified quote.

## RELEASE module schema  (build/backfill/<slug>.py)
```python
RELEASE = {
    "slug": "<keep exact private slug>",
    "date": "YYYY-MM-DD",                 # ISO (for newest-first sort)
    "date_display": "Month D, YYYY",
    "title": "<neutralized>",
    "event": "<short: which investigation/hearing>",
    "summary": "<one neutral paragraph>",
    "source_url": "<paul.senate.gov permalink from private manifest>",
    "source_pdf": "<private source_pdf filename>",   # for exhibit splits; else fine to keep
    "source_pdf_url": None,
    "kind": "exhibits" | "continuous",    # keep private kind
    "section": "fauci",
    "has_page_images": False,
    "link_only": False,
    "claims": [ { "id","number","headline"(neutralized),"body"(neutralized),
                  "facts":[{"text"(neutralized),"cites":[<exhibit/highlight ids>]}],
                  "note": <optional neutral context> } ],
    "exhibits": [ {"id","title"(neutralized),"kind","date","pages":[first,last],"summary"(neutralized)} ],
    "highlights": [ {"id","label"(neutralized),"pages":[first,last]} ],
}
```
Keep whichever of `exhibits` / `highlights` the private release used (some
"exhibits"-kind releases actually only define highlights — that's fine). Claim
`facts[].cites` must reference ids that exist in this release's exhibits/highlights.
