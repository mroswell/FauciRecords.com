/* The Fauci Records — rendering for the releases index, release pages, and
   exhibit pages. Data comes from data/data.js as window.__DATA__
   (works over http:// and file://). */
(function () {
  "use strict";
  var D = window.__DATA__ || { claims: [], exhibits: [], meta: {}, releases: [], site: {} };
  var SITE = D.site || {};
  var RELEASES = D.releases || [];
  var exById = {};
  (D.exhibits || []).forEach(function (e) { exById[e.id] = e; });
  var relBySlug = {};
  RELEASES.forEach(function (r) { relBySlug[r.slug] = r; });

  /* ---------- helpers ---------- */
  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }
  function el(tag, cls, html) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (html != null) n.innerHTML = html;
    return n;
  }
  function getParam(name) {
    var m = new RegExp("[?&]" + name + "=([^&]+)").exec(window.location.search);
    return m ? decodeURIComponent(m[1]) : null;
  }
  function shortLabel(ex) {
    var t = ex.title;
    var dash = t.indexOf("—");
    if (dash > -1) t = t.slice(dash + 1);
    t = t.replace(/^\s*[“"']|[”"']\s*$/g, "").trim();
    if (t.length > 30) t = t.slice(0, 29).trim() + "…";
    return t;
  }
  function kindLabel(k) { return k.charAt(0).toUpperCase() + k.slice(1); }
  function docLink(ex) {
    return '<a class="doclink" href="exhibit.html?id=' + esc(ex.id) + '" title="' +
      esc(ex.title) + '"><span style="text-transform:none;letter-spacing:0">' +
      esc(shortLabel(ex)) + "</span></a>";
  }
  function noteHtml(text) {
    if (!text) return "";
    return '<div class="context-note">' + esc(text) + "</div>";
  }

  function transcriptHtml(text) {
    if (!text) return '<p class="empty">[No machine-readable text on this page.]</p>';
    return text.split(/\n[ \t]*\n/).map(function (block) {
      var lines = block.split("\n");
      var bul = lines.map(function (l) { return l.match(/^\s*([•◦▪])\s+(.*)$/); });
      if (bul.length && bul.every(Boolean)) {
        return '<ul class="bullets">' + bul.map(function (m) {
          var lv = m[1] === "•" ? 1 : (m[1] === "◦" ? 2 : 3);
          return '<li class="lvl' + lv + '">' + esc(m[2]) + "</li>";
        }).join("") + "</ul>";
      }
      var tabular = lines.some(function (l) {
        return (l.match(/\S {2,}/g) || []).length >= 2;
      });
      if (tabular) return '<pre class="tbl">' + esc(block) + "</pre>";
      if (lines.length > 1) {
        return '<p class="stack">' + lines.map(esc).join("<br>") + "</p>";
      }
      return "<p>" + esc(block) + "</p>";
    }).join("");
  }

  function stampHtml(release) {
    var num = (release === null || release === undefined) ? "" :
      '<span class="release-stamp__num">' + esc(String(release)) + "</span>";
    return '<div class="release-stamp">' +
      '<span class="release-stamp__text">Released by Chairman Rand Paul — ' +
      "Entered into the record by Chairman Rand Paul at the July 29, 2026 HSGAC " +
      'Hearing titled, “Testimony of Anthony Fauci”.</span>' + num + "</div>";
  }

  /* ---------- notes toggle (persisted) ---------- */
  function initNotesToggle() {
    var stored = null;
    try { stored = localStorage.getItem("show-notes"); } catch (e) {}
    var on = stored === null ? true : stored === "1";
    var nm = /[?&]notes=([01])/.exec(window.location.search);
    if (nm) { on = nm[1] === "1"; try { localStorage.setItem("show-notes", nm[1]); } catch (e) {} }
    document.body.classList.toggle("show-notes", on);
    var btns = document.querySelectorAll(".notes-toggle");
    function sync() {
      var isOn = document.body.classList.contains("show-notes");
      btns.forEach(function (b) {
        b.setAttribute("aria-pressed", isOn ? "true" : "false");
        var lab = b.querySelector(".label");
        if (lab) lab.textContent = isOn ? "Editor’s notes: on" : "Editor’s notes: off";
      });
    }
    btns.forEach(function (b) {
      b.addEventListener("click", function () {
        var isOn = document.body.classList.toggle("show-notes");
        try { localStorage.setItem("show-notes", isOn ? "1" : "0"); } catch (e) {}
        sync();
      });
    });
    sync();
  }

  /* ---------- releases index (home) ---------- */
  function releaseCard(r) {
    var a = el("a", "relcard");
    a.href = "release.html?id=" + encodeURIComponent(r.slug);
    var counts = [];
    if (r.exhibits && r.exhibits.length) counts.push(r.exhibits.length + " document" + (r.exhibits.length > 1 ? "s" : ""));
    if (r.claims && r.claims.length) counts.push(r.claims.length + " claim" + (r.claims.length > 1 ? "s" : ""));
    if (r.linkOnly) counts.push("linked to paul.senate.gov");
    var chips = counts.map(function (c) { return '<span class="chip chip--release">' + esc(c) + "</span>"; }).join("");
    a.innerHTML =
      '<div class="relcard__top">' +
        '<span class="mono relcard__date">' + esc(r.dateDisplay) + "</span>" +
        '<span class="chip chip--kind">' + esc(r.event) + "</span>" +
      "</div>" +
      '<h3 class="relcard__title">' + esc(r.title) + "</h3>" +
      '<p class="relcard__sum">' + esc(r.summary) + "</p>" +
      '<div class="relcard__foot">' + chips + "</div>";
    return a;
  }

  function renderReleaseIndex() {
    var introEl = document.getElementById("intro");
    if (introEl && SITE.intro) introEl.textContent = SITE.intro;

    var sorted = RELEASES.slice().sort(function (a, b) { return a.date < b.date ? 1 : -1; });
    var fauci = sorted.filter(function (r) { return r.section === "fauci"; });
    var censorship = sorted.filter(function (r) { return r.section === "censorship"; });

    var fWrap = document.getElementById("fauci-releases");
    if (fWrap) fauci.forEach(function (r) { fWrap.appendChild(releaseCard(r)); });
    var fCount = document.getElementById("fauci-count");
    if (fCount) fCount.textContent = fauci.length + " release" + (fauci.length === 1 ? "" : "s");

    var cSec = document.getElementById("censorship-section");
    var cWrap = document.getElementById("censorship-releases");
    if (cWrap && censorship.length) {
      censorship.forEach(function (r) { cWrap.appendChild(releaseCard(r)); });
    } else if (cSec && !censorship.length) {
      cSec.style.display = "none";
    }
  }

  /* ---------- single release page ---------- */
  function renderRelease() {
    var slug = getParam("id");
    var r = relBySlug[slug];
    var root = document.getElementById("release-root");
    if (!r) {
      root.innerHTML = '<div class="exhibit-head"><a class="backlink" href="index.html">← All releases</a>' +
        '<h1 class="exhibit-title">Release not found</h1></div>';
      return;
    }
    document.title = r.title + " — The Fauci Records";
    var pById = {};
    (r.passages || []).forEach(function (p) { pById[p.id] = p; });

    var sourceBtns =
      '<div class="exhibit-actions">' +
        '<a class="btn" href="' + esc(r.sourceUrl) + '" target="_blank" rel="noopener">View this release on paul.senate.gov ↗</a>' +
        (r.sourcePdfUrl ? '<a class="btn btn--ghost" href="' + esc(r.sourcePdfUrl) + '" target="_blank" rel="noopener">Original PDF ↗</a>' : "") +
      "</div>";

    var head = el("div", "exhibit-head");
    head.innerHTML =
      '<a class="backlink" href="index.html">← All releases</a>' +
      '<div class="exhibit-meta">' +
        '<span class="mono" style="font-size:.72rem;color:var(--ink-faint)">' + esc(r.dateDisplay) + "</span>" +
        '<span class="chip chip--kind">' + esc(r.event) + "</span>" +
      "</div>" +
      '<h1 class="exhibit-title">' + esc(r.title) + "</h1>" +
      '<p class="exhibit-summary">' + esc(r.summary) + "</p>" +
      sourceBtns +
      (r.intro ? '<p class="intro" style="margin-top:18px">' + esc(r.intro) + "</p>" : "");
    root.appendChild(head);

    // Slack-export releases get a chat reader.
    if (/proximal-origin-slack/.test(r.slug)) {
      var cr = el("div", "part-readers");
      cr.innerHTML = '<a class="btn" href="chat.html?id=' + encodeURIComponent(r.slug) + '">💬 Read as a chat →</a>';
      root.appendChild(cr);
    }

    // Multi-part link-only releases (e.g. censorship): list the parts.
    if (r.parts && r.parts.length) {
      var pl = el("div", "section");
      var items = r.parts.map(function (p) {
        var href = p.pdf_url || r.sourceUrl;
        var pages = p.pages ? ' <span class="mono" style="color:var(--ink-faint);font-size:.72rem">(' + p.pages.toLocaleString() + " pp.)</span>" : "";
        return '<li class="fact"><span class="fact__text">' +
          '<a href="' + esc(href) + '" target="_blank" rel="noopener">' + esc(p.title) + "</a>" + pages +
          "</span></li>";
      }).join("");
      // Readable views that span multiple source PDFs: the texts (one PDF) as a
      // conversation, and ALL four email volumes merged into one inbox.
      var hasTexts = r.parts.some(function (p) { return p.slug === "conrad-texts"; });
      var hasEmails = r.parts.some(function (p) { return p.slug && p.slug.indexOf("conrad-email") === 0; });
      var readers = (hasTexts || hasEmails) ? '<div class="part-readers">' +
        (hasTexts ? '<a class="btn" href="messages.html?part=conrad-texts">💬 Read the texts as a conversation →</a>' : "") +
        (hasEmails ? '<a class="btn" href="email.html?id=conrad-emails">✉️ Read all four email volumes as one inbox →</a>' : "") +
        "</div>" : "";
      pl.innerHTML = '<div class="section__head"><h2>Parts</h2></div>' + readers +
        '<p class="section__sub">The four email volumes are one continuous 2007–2023 export, split by the committee for file size; the inbox merges them. The source PDFs:</p>' +
        '<ul class="facts">' + items + "</ul>";
      root.appendChild(pl);
    }

    // Transcript (deposition): page-by-page with original page + line numbers.
    if (r.kind === "transcript" && r.transcript && r.transcript.length) {
      var tHead = el("section", "section");
      tHead.innerHTML = '<div class="section__head"><h2>Deposition transcript</h2>' +
        '<span class="count">' + r.transcript.length + " pages</span></div>" +
        '<p class="section__sub">Reproduced from the released PDF with its original page and line numbers. ' +
        'Pages shown as scanned exhibits were transcribed by OCR and may contain minor errors; ' +
        'the original PDF on paul.senate.gov is authoritative.</p>';
      root.appendChild(tHead);
      var tWrap = el("div", "transcript-doc");
      r.transcript.forEach(function (pg) {
        var block = el("div", "tpage");
        var label = pg.label || ("PDF page " + pg.page);
        var textHtml;
        if (pg.lines) {
          textHtml = '<ol class="tlines">' + pg.lines.map(function (l) {
            return '<li value="' + l.n + '">' + esc(l.text) + "</li>";
          }).join("") + "</ol>";
        } else {
          textHtml = '<div class="texhibit">' +
            (pg.ocr ? '<span class="ocr-flag">OCR — scanned page</span>' : "") +
            (pg.body && pg.body.length
              ? pg.body.map(function (t) { return "<p>" + esc(t) + "</p>"; }).join("")
              : '<p class="empty">[No machine-readable text on this page.]</p>') +
            "</div>";
        }
        var header = '<div class="tpage__label mono">' + esc(label) + "</div>";
        if (pg.img) {
          block.innerHTML = header +
            '<div class="pageblock">' +
              '<div class="pageblock__img"><img class="pageblock__scan" loading="lazy" src="' +
                esc(pg.img) + '" alt="Scan of ' + esc(label) + '"></div>' +
              '<div class="transcript">' + textHtml + "</div>" +
            "</div>";
        } else {
          block.innerHTML = header + textHtml;
        }
        tWrap.appendChild(block);
      });
      root.appendChild(tWrap);
    }

    // Claims (attributed to the release).
    if (r.claims && r.claims.length) {
      var cHead = el("section", "section");
      cHead.innerHTML = '<div class="section__head"><h2>What the documents show</h2>' +
        '<span class="count">' + r.claims.length + " claim" + (r.claims.length > 1 ? "s" : "") + "</span></div>" +
        '<div style="margin-top:14px"><button class="notes-toggle" aria-pressed="true" type="button">' +
        '<span class="dot"></span><span class="label">Editor’s notes: on</span></button></div>';
      root.appendChild(cHead);

      var cWrap = el("div", "claims");
      r.claims.forEach(function (c, i) {
        var card = el("article", "claim");
        card.id = c.id;
        card.style.animationDelay = (0.05 * i) + "s";
        var facts = (c.facts || []).map(function (f) {
          var links = (f.exhibits || []).map(function (id) { return exById[id] ? docLink(exById[id]) : ""; }).join("");
          links += (f.cites || []).map(function (cid) {
            var p = pById[cid];
            if (!p) return "";
            var span = p.pages[1] !== p.pages[0] ? p.pages[0] + "–" + p.pages[1] : p.pages[0];
            return '<a class="doclink" href="#pg-' + esc(cid) + '"><span style="text-transform:none;letter-spacing:0">p. ' + span + "</span></a>";
          }).join("");
          return '<li class="fact"><span class="fact__text">' + esc(f.text) + "</span>" +
            '<span class="fact__links">' + links + "</span>" + noteHtml(f.note) + "</li>";
        }).join("");
        card.innerHTML =
          '<div class="claim__num">' + String(c.number).padStart(2, "0") + "</div>" +
          '<div class="claim__body">' +
            '<div class="claim__kicker">Claim ' + c.number + " · As stated in the release</div>" +
            '<h3 class="claim__headline">' + esc(c.headline) + "</h3>" +
            '<p class="claim__text">' + esc(c.body) + "</p>" +
            noteHtml(c.note) +
            '<ul class="facts">' + facts + "</ul>" +
          "</div>";
        cWrap.appendChild(card);
      });
      root.appendChild(cWrap);
    }

    // Documents grid.
    if (r.exhibits && r.exhibits.length) {
      var dHead = el("section", "section");
      dHead.innerHTML = '<div class="section__head"><h2>The released documents</h2>' +
        '<span class="count">' + r.exhibits.length + " document" + (r.exhibits.length > 1 ? "s" : "") + "</span></div>";
      root.appendChild(dHead);
      var grid = el("div", "exgrid");
      r.exhibits.forEach(function (ex) {
        var a = el("a", "excard");
        a.href = "exhibit.html?id=" + ex.id;
        var claims = (ex.claims || []).map(function (n) { return '<span class="claimtag">Claim ' + n + "</span>"; }).join("");
        var release = ex.release ? '<span class="chip chip--release">Release ' + esc(ex.release) + "</span>" : "";
        a.innerHTML =
          '<div class="excard__top"><span class="chip chip--kind">' + esc(kindLabel(ex.kind)) + "</span>" +
            '<span class="mono" style="font-size:.66rem;color:var(--ink-faint)">' + esc(ex.date) + "</span></div>" +
          '<h3 class="excard__title">' + esc(ex.title) + "</h3>" +
          '<p class="excard__sum">' + esc(ex.summary) + "</p>" +
          '<div class="excard__foot">' + claims + release + "</div>";
        grid.appendChild(a);
      });
      root.appendChild(grid);
    }

    // Cited passages: exhibits (with split PDFs) and highlights. Excerpt text
    // shows only when the full document isn't rendered (large releases).
    if (r.passages && r.passages.length) {
      var isDocs = !!(r.exhibits && r.exhibits.length);
      var pHead = el("section", "section");
      pHead.innerHTML = '<div class="section__head"><h2>' + (isDocs ? "Documents" : "Key passages") + "</h2>" +
        '<span class="count">' + r.passages.length + "</span></div>";
      root.appendChild(pHead);
      var pWrap = el("div", "passages");
      r.passages.forEach(function (p) {
        var span = p.pages[1] !== p.pages[0] ? p.pages[0] + "–" + p.pages[1] : p.pages[0];
        var ref = r.document
          ? '<a class="mono passage__pref" href="#p' + p.pages[0] + '">p. ' + span + "</a>"
          : '<span class="mono passage__pref">p. ' + span + "</span>";
        var pdf = p.pdf ? '<a class="btn btn--ghost btn--sm" href="' + esc(p.pdf) + '" download>↓ PDF</a>' : "";
        var summary = p.summary ? '<p class="passage__sum">' + esc(p.summary) + "</p>" : "";
        var excerpt = p.excerpt ? '<div class="texhibit passage__excerpt">' + transcriptHtml(p.excerpt) + "</div>" : "";
        var block = el("article", "passage");
        block.id = "pg-" + p.id;
        block.innerHTML =
          '<div class="passage__head"><h3 class="passage__title">' + esc(p.title || p.label) + "</h3>" + pdf + "</div>" +
          '<div class="passage__meta">' + ref + (p.date ? ' · <span class="mono">' + esc(p.date) + "</span>" : "") + "</div>" +
          summary + excerpt;
        pWrap.appendChild(block);
      });
      root.appendChild(pWrap);
    }

    // Full document (small releases): page-anchored OCR text.
    if (r.document && r.document.length) {
      var dHead = el("section", "section");
      dHead.innerHTML = '<div class="section__head"><h2>Full document</h2>' +
        '<span class="count">' + r.document.length + " pages</span></div>" +
        '<p class="section__sub">Reproduced from the released PDF by text extraction / OCR; redactions appear as in the original. The source PDF on paul.senate.gov is authoritative.</p>';
      root.appendChild(dHead);
      var docWrap = el("div", "transcript-doc");
      r.document.forEach(function (pg) {
        var block = el("div", "tpage");
        block.id = "p" + pg.page;
        block.innerHTML = '<div class="tpage__label mono">Page ' + pg.page + "</div>" +
          '<div class="texhibit">' + transcriptHtml(pg.text) + "</div>";
        docWrap.appendChild(block);
      });
      root.appendChild(docWrap);
    }

    initNotesToggle();
  }

  /* ---------- exhibit page ---------- */
  function renderExhibit() {
    var id = getParam("id");
    var ex = exById[id];
    var root = document.getElementById("exhibit");
    if (!ex) {
      root.innerHTML = '<div class="exhibit-head"><a class="backlink" href="index.html">← Back to the records</a>' +
        '<h1 class="exhibit-title">Document not found</h1></div>';
      return;
    }
    document.title = ex.title + " — The Fauci Records";

    var release = ex.release ? '<span class="chip chip--release">Release ' + esc(ex.release) + "</span>" : "";
    var pagesLabel = ex.pageRange[0] === ex.pageRange[1]
      ? "Source page " + ex.pageRange[0]
      : "Source pages " + ex.pageRange[0] + "–" + ex.pageRange[1];

    // which release does this exhibit belong to? (for the back-link + source line)
    var owner = RELEASES.filter(function (r) {
      return (r.exhibits || []).some(function (e) { return e.id === ex.id; });
    })[0];
    var backHref = owner ? "release.html?id=" + encodeURIComponent(owner.slug) : "index.html";
    var backLabel = owner ? "← " + owner.title : "← Back to the records";

    var supports = (ex.claims || []).map(function (n) {
      var cid = owner ? (owner.claims.filter(function (x) { return x.number === n; })[0] || {}).id : null;
      var href = owner ? "release.html?id=" + encodeURIComponent(owner.slug) + "#" + (cid || "") : "index.html";
      return '<a class="doclink" href="' + esc(href) + '"><span style="text-transform:none;letter-spacing:0">Claim ' + n + "</span></a>";
    }).join("");

    var head = el("div", "exhibit-head");
    head.innerHTML =
      '<a class="backlink" href="' + esc(backHref) + '">' + esc(backLabel) + "</a>" +
      '<h1 class="exhibit-title">' + esc(ex.title) + "</h1>" +
      '<div class="exhibit-meta">' +
        '<span class="chip chip--kind">' + esc(kindLabel(ex.kind)) + "</span>" +
        '<span class="mono" style="font-size:.72rem;color:var(--ink-faint)">' + esc(ex.date) + "</span>" +
        release +
        '<span class="mono" style="font-size:.72rem;color:var(--ink-faint)">' + pagesLabel + "</span>" +
      "</div>" +
      '<p class="exhibit-summary">' + esc(ex.summary) + "</p>" +
      '<div class="exhibit-actions">' +
        '<a class="btn" href="' + esc(ex.pdf) + '" download>↓ Download this document (PDF)</a>' +
        '<a class="btn btn--ghost" href="' + esc(ex.pdf) + '" target="_blank" rel="noopener">Open PDF in new tab</a>' +
      "</div>" +
      (supports ? '<div class="supports"><span class="lbl">Supports</span>' + supports + "</div>" : "");
    root.appendChild(head);

    var pages = el("div", "pages");
    ex.pages.forEach(function (p) {
      var block = el("div", "pageblock");
      var ocrFlag = p.ocr ? '<span class="ocr-flag">OCR transcript</span>' : "<span>Extracted text</span>";
      block.innerHTML =
        '<div class="pageblock__img">' +
          '<img class="pageblock__scan" loading="lazy" src="' + esc(p.img) +
            '" alt="Scan of source page ' + p.page + '">' +
          '<div class="pageblock__label"><span>Page ' + p.page + "</span>" + ocrFlag + "</div>" +
        "</div>" +
        '<div class="transcript"><h4>Transcript — page ' + p.page + "</h4>" +
          stampHtml(p.release) +
          transcriptHtml(p.text) + "</div>";
      pages.appendChild(block);
    });
    root.appendChild(pages);
  }

  /* ---------- boot ---------- */
  document.addEventListener("DOMContentLoaded", function () {
    var page = document.body.getAttribute("data-page");
    if (page === "home") renderReleaseIndex();
    else if (page === "release") renderRelease();
    else if (page === "exhibit") renderExhibit();
  });
})();
