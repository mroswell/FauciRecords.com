"""Parse a compiled-email volume's committed OCR text into threaded messages for
a Gmail-style reader. The email pages are a clean text layer (From:/To:/Cc:/
Subject:/Date: headers, '-----Original Message-----' separators), so no OCR/API
is needed — this reads site/data/text/<slug>/pNNNN.txt and writes
site/data/emails/<out>.json.

USAGE:  cd build && python3 parse_emails.py --slugs conrad-email-1 --out conrad-emails \
            --title "Patricia Conrad — Emails"
"""
import argparse
import json
import os
import re
import glob

FIELD = re.compile(r"^\s*(From|To|Cc|Subject|Date|Sent|Importance)\s*:\s*(.*)$", re.I)
ORIG = re.compile(r"-{2,}\s*Original Message\s*-{2,}", re.I)
STAMP = re.compile(r"Released by Chairman Rand Paul|Entered into the record")


def clean_name(s):
    s = (s or "").strip().strip('"')
    s = re.split(r"\s*<", s)[0]                       # drop <email>
    s = re.sub(r"\s*\((?:NIH|NIAID|OD|HHS|CDC)[^)]*\)", "", s)  # drop (NIH/NIAID)
    s = re.sub(r"\s*\[[A-Za-z]\]", "", s)             # drop [E]/[C]
    s = re.sub(r"[\"{}|<>\[\]]", "", s)               # drop stray OCR junk chars
    s = re.sub(r"\s{2,}", " ", s).strip().strip('"').strip()
    return s or "(unknown)"


def clean_names(s):
    return [clean_name(p) for p in re.split(r";", s or "") if clean_name(p) != "(unknown)"] or ["(unknown)"]


_MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}


def parse_date(s):
    """Return (iso_sort, display) best-effort from an email Date/Sent line."""
    s = (s or "").strip()
    # e.g. "Thu, 22 May 2008 07:35:00 -0400"  or  "Thursday, July 24, 2014 10:34 PM"
    m = re.search(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\s+(\d{4})(?:\s+(\d{1,2}):(\d{2}))?", s)
    if m:
        d, mon, y, hh, mm = m.group(1), m.group(2).lower(), m.group(3), m.group(4) or "0", m.group(5) or "0"
        if mon in _MONTHS:
            return (f"{y}-{_MONTHS[mon]:02d}-{int(d):02d}T{int(hh):02d}:{int(mm):02d}", s)
    m = re.search(r"([A-Za-z]{3})[a-z]*\s+(\d{1,2}),\s+(\d{4})(?:\s+(\d{1,2}):(\d{2})\s*([AP]M)?)?", s)
    if m:
        mon, d, y, hh, mm, ap = (m.group(1).lower(), m.group(2), m.group(3),
                                 m.group(4) or "0", m.group(5) or "0", (m.group(6) or "").upper())
        if mon in _MONTHS:
            h = int(hh)
            if ap == "PM" and h < 12:
                h += 12
            if ap == "AM" and h == 12:
                h = 0
            return (f"{y}-{_MONTHS[mon]:02d}-{int(d):02d}T{h:02d}:{int(mm):02d}", s)
    return ("", s)


def _noise(line):
    """True if a line looks like OCR gibberish from a scanned image/photo."""
    s = line.strip().lstrip(">").strip()
    if len(s) < 3:
        return False
    letters = sum(c.isalpha() for c in s)
    if letters / max(len(s), 1) < 0.55:
        return True
    toks = s.split()
    if len(toks) >= 5:
        tiny = sum(1 for t in toks if len(t.strip(".,-'\"|")) <= 2)
        if tiny / len(toks) > 0.5:
            return True
    return False


def clean_body(body):
    """Drop OCR-noise lines (scanned photos/attachments), collapsing a run into
    a single [image] marker so the message body stays readable."""
    out, run = [], 0
    for ln in body.split("\n"):
        if _noise(ln):
            run += 1
            continue
        if run >= 2:
            out.append("[image]")
        run = 0
        out.append(ln)
    if run >= 2:
        out.append("[image]")
    # Collapse [image] markers plus any leftover short OCR fragments (stray
    # characters from a photo that slipped past _noise) into a single [image].
    collapsed, injunk = [], False
    for ln in out:
        s = ln.strip()
        if s == "":
            if not injunk:
                collapsed.append("")
            continue
        if s == "[image]":
            if not injunk:
                collapsed.append("[image]")
            injunk = True
            continue
        # Inside an image region, drop short OCR fragments until a real line of
        # text resumes (>= 40 chars or >= 5 words). This swallows stray pieces of
        # a photo that slipped past _noise and sit between [image] markers.
        words = len(re.findall(r"[A-Za-z]{3,}", s))
        if injunk and len(s) < 40 and words < 5:
            continue
        injunk = False
        collapsed.append(ln)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(collapsed)).strip()


def load_pages(root, slug):
    """Return list of (page, text) from committed OCR, stamp-stripped."""
    out = []
    for f in sorted(glob.glob(os.path.join(root, "site", "data", "text", slug, "p*.txt"))):
        page = int(re.findall(r"\d+", os.path.basename(f))[0])
        lines = [ln for ln in open(f).read().splitlines() if not STAMP.search(ln)]
        out.append((page, "\n".join(lines)))
    return out


def split_messages(pages):
    """Yield message dicts by detecting header blocks (From: ... Subject: ... Date:)."""
    # join pages, remember which page each line came from
    lines, line_page = [], []
    for page, text in pages:
        for ln in text.split("\n"):
            lines.append(ln)
            line_page.append(page)

    # a message starts at a 'From:' line that has a Subject and a Date/Sent nearby
    starts = []
    for i, ln in enumerate(lines):
        m = FIELD.match(ln)
        if m and m.group(1).lower() == "from":
            window = "\n".join(lines[i:i + 10]).lower()
            if "subject:" in window and ("date:" in window or "sent:" in window):
                starts.append(i)
    starts.append(len(lines))

    for a, b in zip(starts, starts[1:]):
        hdr = {}
        j = a
        while j < b:
            m = FIELD.match(lines[j])
            if m:
                hdr.setdefault(m.group(1).lower(), m.group(2).strip())
                j += 1
            elif lines[j].strip() == "" and hdr.get("subject") is not None:
                j += 1
                break
            else:
                j += 1
                if j - a > 12:
                    break
        body_lines = [ln for ln in lines[j:b] if not ORIG.search(ln)]
        body = clean_body("\n".join(body_lines))
        iso, disp = parse_date(hdr.get("date") or hdr.get("sent"))
        yield {
            "from": clean_name(hdr.get("from")),
            "to": clean_names(hdr.get("to")),
            "cc": clean_names(hdr.get("cc")) if hdr.get("cc") else [],
            "subject": (hdr.get("subject") or "(no subject)").strip(),
            "date_iso": iso, "date": disp,
            "body": body, "page": line_page[a],
        }


def thread_key(subject):
    s = re.sub(r"^\s*((RE|FW|FWD|AW)\s*:\s*)+", "", subject, flags=re.I).strip()
    return s.lower() or "(no subject)"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slugs", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--title", default="Emails")
    args = ap.parse_args()
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    msgs = []
    for slug in args.slugs:
        pages = load_pages(root, slug)
        for m in split_messages(pages):
            m["slug"] = slug
            msgs.append(m)

    # group into threads by normalized subject
    threads = {}
    for m in msgs:
        threads.setdefault(thread_key(m["subject"]), []).append(m)
    out_threads = []
    for key, items in threads.items():
        items.sort(key=lambda x: x["date_iso"] or "")
        subj = next((i["subject"] for i in items if i["subject"] != "(no subject)"), items[0]["subject"])
        out_threads.append({
            "subject": re.sub(r"^\s*((RE|FW|FWD)\s*:\s*)+", "", subj, flags=re.I).strip() or "(no subject)",
            "lastDate": max((i["date_iso"] for i in items), default=""),
            "participants": sorted({i["from"] for i in items}),
            "messages": items,
        })
    out_threads.sort(key=lambda t: t["lastDate"], reverse=True)

    data = {"title": args.title, "count": len(msgs), "threads": out_threads}
    out_path = os.path.join(root, "site", "data", "emails", args.out + ".json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    json.dump(data, open(out_path, "w"), indent=1, ensure_ascii=False)
    print(f"parsed {len(msgs)} messages into {len(out_threads)} threads -> {out_path}")


if __name__ == "__main__":
    main()
