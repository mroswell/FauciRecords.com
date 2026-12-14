"""Parse a released Slack-export volume's committed OCR text into chat messages
for a Slack-style reader. Format per message:

    [Sender Name]
    message text (may span lines)
    [YYYY-MM-DD HH:MM:SS]

No OCR/API needed — reads site/data/text/<slug>/*.txt and writes
site/data/chat/<out>.json.

USAGE:  cd build && python3 parse_slack.py --slug 2026-07-21_proximal-origin-slack-am \
            --title "Proximal Origin Slack — Morning"
"""
import argparse
import glob
import json
import os
import re

TS = re.compile(r"^\s*\[(\d{4}-\d{2}-\d{2})\s+(\d{2}:\d{2}:\d{2})\]\s*$")
SENDER = re.compile(r"^\s*\[([A-Z][A-Za-z.'’-]*(?:\s+[A-Z][A-Za-z.'’-]*){0,3})\]\s*$")
DROP = re.compile(r"Released by Chairman Rand Paul|SLACK[_\s]?\d+|Entered into the record")


def parse(root, slug):
    msgs = []
    cur = None
    for f in sorted(glob.glob(os.path.join(root, "site", "data", "text", slug, "p*.txt"))):
        page = int(re.findall(r"\d+", os.path.basename(f))[0])
        for raw in open(f).read().split("\n"):
            line = raw.rstrip()
            if DROP.search(line):
                continue
            mts = TS.match(line)
            if mts:
                if cur:
                    cur["ts"] = mts.group(1) + "T" + mts.group(2)
                continue
            msn = SENDER.match(line)
            if msn and msn.group(1).replace(" ", "").isupper():
                msn = None   # reject all-caps banners like "EXTERNAL EMAIL"
            if msn and not TS.match(line):
                if cur and (cur["text"] or "").strip():
                    msgs.append(cur)
                cur = {"from": msn.group(1).strip(), "text": "", "ts": "", "page": page}
                continue
            if cur is not None and line.strip():
                cur["text"] = (cur["text"] + "\n" + line).strip() if cur["text"] else line.strip()
    if cur and (cur["text"] or "").strip():
        msgs.append(cur)
    return msgs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slug", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--out")
    args = ap.parse_args()
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out = args.out or args.slug
    msgs = parse(root, args.slug)
    participants = sorted({m["from"] for m in msgs})
    data = {"title": args.title, "slug": args.slug, "count": len(msgs),
            "participants": participants, "messages": msgs}
    path = os.path.join(root, "site", "data", "chat", out + ".json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(data, open(path, "w"), indent=1, ensure_ascii=False)
    print(f"parsed {len(msgs)} messages from {len(participants)} people -> {path}")


if __name__ == "__main__":
    main()
