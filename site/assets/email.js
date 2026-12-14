/* Gmail-style reader (prototype) for released emails. Loads data/emails/<id>.json
   (threaded messages parsed from the committed OCR text) and renders an inbox:
   a thread list that opens into a reading view. */
(function () {
  "use strict";

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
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
  // "Conrad, Patricia" -> "Patricia Conrad"
  function nm(s) {
    var m = /^([^,]+),\s*(.+)$/.exec(s || "");
    return m ? (m[2] + " " + m[1]).trim() : (s || "(unknown)");
  }
  function firstName(s) { var p = nm(s).split(" "); return p[0]; }
  var MONTHS = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];
  function fmtIso(iso) {
    if (!iso) return "";
    var d = iso.slice(0, 10).split("-");
    return MONTHS[+d[1] - 1] + " " + (+d[2]) + ", " + d[0];
  }
  function snippet(body, n) { return (body || "").replace(/\s+/g, " ").trim().slice(0, n || 100); }

  var data, root, id;

  function header(extra) {
    return '<div class="exhibit-head">' +
      '<a class="backlink" href="release.html?id=2026-12-09_conrad-deposition">← Conrad deposition release</a>' +
      '<h1 class="exhibit-title">' + esc(data.title) + "</h1>" +
      '<p class="exhibit-summary">' + data.count.toLocaleString() + " messages in " + data.threads.length.toLocaleString() + " threads, reconstructed from the released email PDFs and grouped into conversations. Redactions, including email addresses, appear as in the original.</p>" +
      '<p class="exhibit-summary">These emails were released with Patricia Conrad’s HSGAC deposition and span 2007–2023 — mostly correspondence between Conrad (Dr. Fauci’s longtime special assistant) and Dr. Fauci, along with other NIAID colleagues.</p>' +
      '<p class="exhibit-summary">They range from scheduling and personal notes to official NIAID business. The search below covers every message’s full text.</p>' +
      (extra || "");
  }

  var query = "";

  // Build the inbox chrome (header + search box) ONCE, then only refresh rows —
  // re-rendering the input on each keystroke was dropping/scrambling characters.
  function renderInbox() {
    root.innerHTML = "";
    root.appendChild(el("div", null, header(
      '<div class="searchbox mail-search"><span class="icn">⌕</span>' +
      '<input id="mail-q" type="search" autocomplete="off" placeholder="Search these emails…" value="' + esc(query) + '"></div>')));
    var list = el("div", "maillist");
    list.id = "maillist";
    root.appendChild(list);
    var input = document.getElementById("mail-q");
    input.addEventListener("input", function () {
      clearTimeout(input._t);
      input._t = setTimeout(function () { renderRows(input.value); }, 140);
    });
    renderRows(query);
  }

  function renderRows(q) {
    query = q || "";
    var list = document.getElementById("maillist");
    if (!list) return;
    list.innerHTML = "";
    var ql = query.toLowerCase();
    var shown = 0;
    data.threads.forEach(function (t, ti) {
      if (ql) {
        var hay = (t.subject + " " + t.participants.join(" ") + " " +
          t.messages.map(function (m) { return m.body; }).join(" ")).toLowerCase();
        if (hay.indexOf(ql) < 0) return;
      }
      shown++;
      var people = t.participants.map(firstName).join(", ");
      var last = t.messages[t.messages.length - 1];
      var row = el("a", "mailrow");
      row.href = "#t" + ti;   // native hash nav -> pushes history so Back returns here
      row.innerHTML =
        '<span class="mailrow__people">' + esc(people) + (t.messages.length > 1 ? ' <span class="mailrow__n">' + t.messages.length + "</span>" : "") + "</span>" +
        '<span class="mailrow__main"><span class="mailrow__subj">' + esc(t.subject) + "</span>" +
        '<span class="mailrow__snip"> — ' + esc(snippet(last.body, 120)) + "</span></span>" +
        '<span class="mailrow__date">' + esc(fmtIso(t.lastDate)) + "</span>";
      list.appendChild(row);
    });
    if (!shown) list.appendChild(el("p", "section__sub", "No messages match “" + esc(query) + "”."));
  }

  function openThread(ti) {
    var t = data.threads[ti];
    root.innerHTML = "";
    var back = el("div", "exhibit-head");
    back.innerHTML = '<a class="backlink" href="#" id="mail-back">← Inbox</a>' +
      '<h1 class="exhibit-title" style="font-size:1.6rem">' + esc(t.subject) + "</h1>" +
      '<p class="exhibit-summary">' + t.messages.length + " message" + (t.messages.length > 1 ? "s" : "") + "</p>";
    root.appendChild(back);
    document.getElementById("mail-back").addEventListener("click", function (e) { e.preventDefault(); location.hash = ""; });

    var wrap = el("div", "mailthread");
    t.messages.forEach(function (m) {
      var msg = el("article", "mailmsg");
      var to = (m.to || []).map(nm).join(", ");
      var cc = (m.cc && m.cc.length) ? '<div class="mailmsg__line"><b>Cc:</b> ' + esc(m.cc.map(nm).join(", ")) + "</div>" : "";
      var hasImgs = m.images && m.images.length;
      // when we have the real photo(s), drop the "[image]" text placeholders
      var bodyText = hasImgs ? (m.body || "").replace(/\[image\]/g, "").replace(/\n{3,}/g, "\n\n").trim()
                             : (m.body || "");
      var imgsHtml = hasImgs ? '<div class="mailmsg__imgs">' + m.images.map(function (src) {
        return '<a href="' + esc(src) + '" target="_blank" rel="noopener"><img class="mailmsg__img" loading="lazy" src="' + esc(src) + '" alt="Attached photo"></a>';
      }).join("") + "</div>" : "";
      msg.innerHTML =
        '<div class="mailmsg__head">' +
          '<div class="mailmsg__from">' + esc(nm(m.from)) + "</div>" +
          '<div class="mailmsg__date">' + esc(fmtIso(m.date_iso) || m.date || "") + "</div>" +
        "</div>" +
        '<div class="mailmsg__line"><b>To:</b> ' + esc(to) + "</div>" + cc +
        '<div class="mailmsg__body">' +
          (bodyText.trim() || hasImgs
            ? esc(bodyText).replace(/\n/g, "<br>")
            : (data.sources && data.sources[m.slug]
                ? '<a href="' + esc(data.sources[m.slug]) + "#page=" + m.page + '" target="_blank" rel="noopener" style="color:var(--oxblood)">[no readable text — open the original PDF, page ' + m.page + "]</a>"
                : '<span style="color:var(--ink-faint);font-style:italic">[no readable text]</span>')) +
          imgsHtml + "</div>";
      wrap.appendChild(msg);
    });
    root.appendChild(wrap);
    window.scrollTo(0, 0);
  }

  function route() {
    if (!data) return;
    var m = /^#t(\d+)$/.exec(location.hash || "");
    if (m) openThread(+m[1]); else renderInbox();
  }

  document.addEventListener("DOMContentLoaded", function () {
    id = getParam("id") || "conrad-emails";
    root = document.getElementById("email-root");
    fetch("data/emails/" + id + ".json")
      .then(function (r) { return r.json(); })
      .then(function (d) {
        data = d;
        document.title = data.title + " — The Fauci Records";
        window.addEventListener("hashchange", route);
        route();
      })
      .catch(function () {
        root.innerHTML = '<div class="exhibit-head"><a class="backlink" href="index.html">← All releases</a>' +
          '<h1 class="exhibit-title">Inbox not found</h1></div>';
      });
  });
})();
