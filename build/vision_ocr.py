"""Batch vision-OCR a scanned message/email volume into structured messages,
using the Anthropic API. Reads the API key from the environment — this script
never hard-codes or reads a key from another project.

USAGE (you supply the key; it is read from the environment only):
    cd build
    ANTHROPIC_API_KEY=... python3 vision_ocr.py \
        --pdf ../sources/2026.12.09_Conrad-Texts_FINAL_FINAL_Redacted_UPDATED.pdf \
        --slug conrad-texts --first 2 --last 438

Output: ../site/data/messages/<slug>.json (the full threaded conversation, text
only — small). Each page is rendered to a TEMP file for the API and discarded;
a small thumbnail is kept ONLY for pages that contain a photo attachment
(../site/assets/pages/<slug>/pNNNN-thumb.png), so the repo stays lean.

Model: defaults to claude-sonnet-4-6 (strong vision, reasonable cost). Override
with --model (claude-haiku-4-5-20251001 for cheaper bulk, claude-opus-4-8 for
max quality). For very large runs the Message Batches API is ~50% cheaper; this
runs synchronously for visibility. Resumable: re-running updates by page.

Requires: `pip install anthropic`, plus poppler's pdftoppm on PATH.
"""
import argparse
import base64
import json
import os
import subprocess
import sys
import tempfile
import time
import re


def _create(client, **kw):
    """client.messages.create with exponential backoff on transient API errors
    (rate limits, overloaded, 5xx, timeouts) — so big batches don't die midway."""
    delay = 2
    for attempt in range(7):
        try:
            return client.messages.create(**kw)
        except Exception as e:
            msg = str(e).lower()
            transient = any(s in msg for s in (
                "overloaded", "rate", "429", "529", "500", "502", "503",
                "timeout", "timed out", "connection", "temporarily"))
            if transient and attempt < 6:
                time.sleep(delay)
                delay = min(delay * 2, 30)
                continue
            raise

MESSAGES_TOOL = {
    "name": "emit_messages",
    "description": "Return every message visible on this page of a released "
                   "message/email export, in reading order.",
    "input_schema": {
        "type": "object",
        "properties": {
            "messages": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "from": {"type": "string", "description": "sender name/label shown on the bubble"},
                        "dir": {"type": "string", "enum": ["sent", "received", "unknown"],
                                "description": "sent = the device owner's outgoing message (often a colored bubble); received = the other party"},
                        "ts": {"type": "string", "description": "ISO 8601 timestamp if shown, else empty"},
                        "text": {"type": "string", "description": "verbatim message text; keep [redacted] where blacked out; empty string if photo-only"},
                        "photo": {"type": "boolean", "description": "true if the message is/contains an image attachment"},
                    },
                    "required": ["from", "dir", "text"],
                },
            }
        },
        "required": ["messages"],
    },
}

PROMPT = (
    "This is one page of a congressionally-released export of text messages (or "
    "emails). Transcribe EVERY message bubble on the page verbatim, in reading "
    "order, including ones with light text on a colored background — do not skip "
    "any. For each record: the sender label shown, whether it was sent or "
    "received (bubble color/alignment is the cue), the timestamp if present, the "
    "exact text (write [redacted] for blacked-out spans; empty text if the "
    "message is only a photo), and whether it contains a photo. Return via the "
    "emit_messages tool. Do not invent content that isn't on the page."
)


def _iso(ts):
    """Normalize a timestamp to 'YYYY-MM-DDTHH:MM'. The model often returns the
    raw on-screen format (e.g. '5/12/2015 2:30:55.000 PM') instead of ISO."""
    ts = (ts or "").strip()
    if re.match(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}", ts):
        return ts[:16]
    m = re.match(r"(\d{1,2})/(\d{1,2})/(\d{2,4})\s+(\d{1,2}):(\d{2})(?::\d{2})?(?:\.\d+)?\s*([AaPp][Mm])?", ts)
    if not m:
        return ""
    mo, da, yr, hh, mm, ap = m.groups()
    yr = int(yr); yr = yr + 2000 if yr < 100 else yr
    hh = int(hh); ap = (ap or "").upper()
    if ap == "PM" and hh < 12:
        hh += 12
    if ap == "AM" and hh == 12:
        hh = 0
    return f"{yr:04d}-{int(mo):02d}-{int(da):02d}T{hh:02d}:{int(mm):02d}"


DOC_PROMPT = (
    "Transcribe this scanned page verbatim into clean plain text. Preserve "
    "paragraph breaks, dates, and quotation marks exactly. Do NOT summarize, "
    "correct spelling, re-order, or add anything — output only the exact text "
    "on the page. Output PLAIN TEXT ONLY: do not add any Markdown formatting — "
    "no **bold**, no *italics*, no # headings, no bullets that aren't on the "
    "page. If the page has no readable text, output nothing."
)


def _strip_md(t):
    """Remove Markdown a vision model may add despite instructions, WITHOUT
    touching literal asterisk runs in the source (e.g. the committee's
    '*****Very important' emphasis markers)."""
    runs = []
    t = re.sub(r"\*{3,}", lambda m: (runs.append(m.group(0)) or "\x00R\x00"), t)
    t = t.replace("**", "")                      # drop **bold** pairs only
    for r in runs:
        t = t.replace("\x00R\x00", r, 1)         # restore protected runs
    t = re.sub(r"(?m)^\s{0,3}#{1,6}\s+", "", t)  # drop markdown headings
    return t


def run_document(args, client, root):
    """Re-OCR a scanned prose document with a vision model, overwriting the
    committed per-page text (site/data/text/<slug>/pNNNN.txt)."""
    tdir = os.path.join(root, "site", "data", "text", args.slug)
    os.makedirs(tdir, exist_ok=True)
    for page in range(args.first, args.last + 1):
        try:
            with tempfile.TemporaryDirectory() as td:
                png = render_temp(args.pdf, page, td)
                b64 = base64.b64encode(open(png, "rb").read()).decode()
            resp = _create(
                client,
                model=args.model, max_tokens=4096,
                messages=[{"role": "user", "content": [
                    {"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": b64}},
                    {"type": "text", "text": DOC_PROMPT},
                ]}],
            )
            text = "".join(b.text for b in resp.content if b.type == "text").strip()
            text = "\n".join(ln for ln in text.splitlines()
                             if "Released by Chairman Rand Paul" not in ln
                             and "Entered into the record" not in ln)
            text = _strip_md(text)
            with open(os.path.join(tdir, f"p{page:04d}.txt"), "w") as f:
                f.write(text + "\n")
            print(f"p{page:04d}: {len(text)} chars", flush=True)
        except Exception as e:
            print(f"p{page:04d}: ERROR {type(e).__name__}: {e}", flush=True)
    print(f"→ re-OCR'd {args.last - args.first + 1} pages into {tdir}")


def render_temp(pdf, page, tmpdir):
    base = os.path.join(tmpdir, "p")
    subprocess.run(["pdftoppm", "-f", str(page), "-l", str(page), "-r", "200",
                    "-png", "-singlefile", pdf, base], check=True)
    return base + ".png"


def render_thumb(pdf, page, out_base, width=480):
    subprocess.run(["pdftoppm", "-f", str(page), "-l", str(page), "-scale-to-x", str(width),
                    "-scale-to-y", "-1", "-png", "-singlefile", pdf, out_base], check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", required=True)
    ap.add_argument("--slug", required=True)
    ap.add_argument("--first", type=int, required=True)
    ap.add_argument("--last", type=int, required=True)
    ap.add_argument("--model", default="claude-sonnet-4-6")
    ap.add_argument("--mode", default="messages", choices=["messages", "document"])
    args = ap.parse_args()

    if not os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("ANTHROPIC_API_KEY is not set in the environment.")
    try:
        import anthropic
    except ImportError:
        sys.exit("Install the SDK first:  pip install anthropic")

    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.dirname(here)

    if args.mode == "document":
        run_document(args, anthropic.Anthropic(), root)
        return

    img_dir = os.path.join(root, "site", "assets", "pages", args.slug)
    os.makedirs(img_dir, exist_ok=True)
    out_json = os.path.join(root, "site", "data", "messages", args.slug + ".json")
    os.makedirs(os.path.dirname(out_json), exist_ok=True)

    if os.path.exists(out_json):
        doc = json.load(open(out_json))
    else:
        doc = {"part": args.slug, "title": args.slug, "ocrSource": "vision",
               "participants": {"Fauci": {"side": "right"}, "Conrad": {"side": "left"}},
               "messages": []}
    by_page = {}
    for m in doc.get("messages", []):
        by_page.setdefault(m.get("page"), []).append(m)

    client = anthropic.Anthropic()
    def save():
        doc["messages"] = [m for p in sorted(by_page) for m in by_page[p]]
        json.dump(doc, open(out_json, "w"), indent=2, ensure_ascii=False)

    for page in range(args.first, args.last + 1):
        try:
            with tempfile.TemporaryDirectory() as td:
                png = render_temp(args.pdf, page, td)
                b64 = base64.b64encode(open(png, "rb").read()).decode()
            resp = _create(
                client,
                model=args.model,
                max_tokens=4096,
                tools=[MESSAGES_TOOL],
                tool_choice={"type": "tool", "name": "emit_messages"},
                messages=[{"role": "user", "content": [
                    {"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": b64}},
                    {"type": "text", "text": PROMPT},
                ]}],
            )
            msgs = []
            for block in resp.content:
                if block.type == "tool_use":
                    msgs = block.input.get("messages", [])
            msgs = [m for m in msgs if isinstance(m, dict)]   # the model occasionally emits a bare string
            for m in msgs:
                m["page"] = page
                m["ts"] = _iso(m.get("ts"))
            by_page[page] = msgs
            if any(m.get("photo") for m in msgs):
                render_thumb(args.pdf, page, os.path.join(img_dir, f"p{page:04d}-thumb"))
            print(f"p{page:04d}: {len(msgs)} messages"
                  + ("  [+photo]" if any(m.get('photo') for m in msgs) else ""), flush=True)
        except Exception as e:
            print(f"p{page:04d}: ERROR {type(e).__name__}: {e}", flush=True)
            by_page.setdefault(page, [])
        if page % 25 == 0:
            save()   # checkpoint so a crash can't lose the whole run

    save()
    print(f"→ wrote {len(doc['messages'])} messages to {out_json}")


if __name__ == "__main__":
    main()
