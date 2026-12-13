"""One-off: ingest the 5 Conrad companion parts (texts + 4 email volumes) into
committed per-page OCR text for search. Texts are scanned (OCR); the email
volumes have text layers (fast). Run from build/:  python3 _ingest_conrad_parts.py
"""
import ingest_transcript as it

PARTS = [
    ("conrad-texts",    "2026.12.09_Conrad-Texts_FINAL_FINAL_Redacted_UPDATED.pdf", 438),
    ("conrad-email-1",  "2026.12.09_Conrad-Compiled-Email-FINAL_Release_Part1_Redacted.pdf", 445),
    ("conrad-email-2",  "2026.12.09_Conrad-Compiled-Email-FINAL_Release_Part2_Redacted.pdf", 445),
    ("conrad-email-3a", "2026.12.09_Conrad-Compiled-Email-FINAL_Release_Part3_Part1.pdf", 223),
    ("conrad-email-3b", "2026.12.09_Conrad-Compiled-Email-FINAL_Release_Part3_Part2_Redacted.pdf", 222),
]

for slug, fname, n in PARTS:
    print(f"=== ingesting {slug} ({n}pp) ===", flush=True)
    it.ingest(slug, fname, n)
print("ALL CONRAD PARTS INGESTED", flush=True)
