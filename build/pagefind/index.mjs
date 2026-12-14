/* Build the Pagefind search index for faucirecords.com using the Node indexing
 * API (https://pagefind.app/docs/node-api/). The site renders content from
 * data.js at runtime, so there is no static HTML for Pagefind's crawler to read;
 * instead we feed it one custom record per searchable unit (document, claim,
 * transcript, link-only release) straight from the build data.
 *
 * Output: site/pagefind/  (committed, served statically, loaded by search.html)
 * Run:    node build/pagefind/index.mjs   (invoked by build.sh)
 */
import * as pagefind from "pagefind";
import { readFileSync, readdirSync, existsSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const HERE = dirname(fileURLToPath(import.meta.url));
const SITE = join(HERE, "..", "..", "site");
const data = JSON.parse(readFileSync(join(SITE, "data", "releases.json"), "utf8"));

function clean(s) { return String(s || "").replace(/\s+/g, " ").trim(); }

// Drop release-stamp boilerplate lines so they don't pollute the search index.
const STAMP = [/Released by Chairman Rand Paul/, /Entered into the record by Chairman Rand Paul/];
function stripStamp(s) {
  return s.split("\n").filter((ln) => !STAMP.some((re) => re.test(ln))).join("\n");
}

const { index } = await pagefind.createIndex();
let n = 0;
async function add(url, content, meta) {
  content = clean(content);
  if (!content) return;
  await index.addCustomRecord({ url, content, language: "en", meta });
  n++;
}

for (const r of data.releases) {
  const relLabel = `${r.title} · ${r.dateDisplay}`;

  // The release itself (so link-only releases are findable too).
  await add(`release.html?id=${encodeURIComponent(r.slug)}`,
    `${r.title}. ${r.event}. ${r.summary}`,
    { title: r.title, type: "Release", release: r.title, date: r.dateDisplay });

  // Claims (as stated in the release).
  for (const c of r.claims || []) {
    const facts = (c.facts || []).map((f) => f.text).join(" ");
    await add(`release.html?id=${encodeURIComponent(r.slug)}#${c.id}`,
      `${c.headline} ${c.body} ${facts}`,
      { title: `Claim ${c.number}: ${c.headline}`, type: "Claim", release: relLabel });
  }

  // Documents / exhibits (scan + transcript text).
  for (const ex of r.exhibits || []) {
    await add(`exhibit.html?id=${encodeURIComponent(ex.id)}`,
      `${ex.title} ${ex.summary} ${ex.fullText || ""}`,
      { title: ex.title, type: "Document", release: relLabel });
  }

  // Full document text from the committed per-page OCR (covers large docs whose
  // full text is not inlined in releases.json). Skipped for link-only releases.
  const tdir = join(SITE, "data", "text", r.slug);
  if (!r.linkOnly && existsSync(tdir)) {
    const body = readdirSync(tdir)
      .filter((f) => /^p\d+\.txt$/.test(f))
      .sort()
      .map((f) => stripStamp(readFileSync(join(tdir, f), "utf8")))
      .join(" ");
    await add(`release.html?id=${encodeURIComponent(r.slug)}`,
      `${r.title} ${body}`,
      { title: `${r.title} — document`, type: "Document", release: relLabel });
  }

  // Multi-part companion documents (e.g. Conrad texts/email volumes): index
  // each part's full OCR text; search results open the original PDF. The text
  // is NOT inlined into data.js — only the search index carries it.
  for (const part of r.parts || []) {
    if (!part.slug) continue;
    // conrad-texts / conrad-email-* are indexed from the reader JSON below
    // (vision OCR / parsed inbox), not the lossy Tesseract text dir.
    if (part.slug === "conrad-texts" || part.slug.startsWith("conrad-email")) continue;
    const ptdir = join(SITE, "data", "text", part.slug);
    if (!existsSync(ptdir)) continue;
    const body = readdirSync(ptdir)
      .filter((f) => /^p\d+\.txt$/.test(f))
      .sort()
      .map((f) => stripStamp(readFileSync(join(ptdir, f), "utf8")))
      .join(" ");
    await add(part.pdf_url || `release.html?id=${encodeURIComponent(r.slug)}`,
      `${r.title} — ${part.title} ${body}`,
      { title: `${r.title} — ${part.title}`, type: "Document", release: relLabel });
  }

  // Conrad text messages: index the full vision-OCR'd conversation (so Fauci's
  // "sent" side is searchable) — results open the conversation reader.
  if ((r.parts || []).some((p) => p.slug === "conrad-texts")) {
    const tj = join(SITE, "data", "messages", "conrad-texts.json");
    if (existsSync(tj)) {
      const t = JSON.parse(readFileSync(tj, "utf8"));
      const body = t.messages.map((m) => m.text).filter(Boolean).join(" ");
      await add("messages.html?part=conrad-texts", `${r.title} — text messages ${body}`,
        { title: `${r.title} — text messages`, type: "Messages", release: relLabel });
    }
  }
  // Conrad emails: one search record per thread, deep-linked into the inbox.
  if ((r.parts || []).some((p) => p.slug && p.slug.startsWith("conrad-email"))) {
    const ej = join(SITE, "data", "emails", "conrad-emails.json");
    if (existsSync(ej)) {
      const e = JSON.parse(readFileSync(ej, "utf8"));
      for (let i = 0; i < e.threads.length; i++) {
        const th = e.threads[i];
        const body = th.messages.map((m) => `${m.from} ${(m.to || []).join(" ")} ${m.body}`).join(" ");
        await add(`email.html?id=conrad-emails#t${i}`, `${th.subject} ${body}`,
          { title: th.subject || "(email thread)", type: "Email", release: relLabel });
      }
    }
  }

  // Deposition transcript (one record for the whole transcript).
  if (r.kind === "transcript" && Array.isArray(r.transcript)) {
    const body = r.transcript.map((pg) => {
      if (pg.lines) return pg.lines.map((l) => l.text).join(" ");
      return (pg.body || []).join(" ");
    }).join(" ");
    await add(`release.html?id=${encodeURIComponent(r.slug)}`,
      `${r.title} ${body}`,
      { title: `${r.title} — transcript`, type: "Transcript", release: relLabel });
  }
}

const { errors } = await index.writeFiles({ outputPath: join(SITE, "pagefind") });
await pagefind.close();
if (errors && errors.length) { console.error(errors); process.exit(1); }
console.log(`Pagefind: indexed ${n} records → site/pagefind/`);
