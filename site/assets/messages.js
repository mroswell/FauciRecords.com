/* Threaded "messages" reader (prototype) with an OCR chooser.
   Loads data/messages/<part>.json (vision-OCR'd structured messages) and renders
   a conversation; a "Compare OCR" view shows, per page, the scan + the raw
   Tesseract text + the vision-reconstructed messages side by side. */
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
  var MONTHS = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];
  function fmtDate(ts) { var d = ts.slice(0, 10).split("-"); return MONTHS[+d[1] - 1] + " " + (+d[2]) + ", " + d[0]; }
  function fmtTime(ts) {
    var t = ts.slice(11, 16).split(":"); var h = +t[0], m = t[1];
    var ap = h < 12 ? "AM" : "PM"; h = h % 12 || 12;
    return h + ":" + m + " " + ap;
  }
  function pad4(p) { return ("000" + p).slice(-4); }
  function scan(part, p) { return "assets/pages/" + part + "/p" + pad4(p) + ".png"; }

  var part, data, root;

  function renderHeader() {
    var h = el("div", "exhibit-head");
    h.innerHTML =
      '<a class="backlink" href="release.html?id=2026-12-09_conrad-deposition">← Conrad deposition release</a>' +
      '<h1 class="exhibit-title">' + esc(data.title) + "</h1>" +
      (data.note ? '<p class="exhibit-summary">' + esc(data.note) + "</p>" : "") +
      '<div class="exhibit-actions">' +
        '<a class="btn btn--ghost" href="' + esc(data.sourcePdfUrl) + '" target="_blank" rel="noopener">Original PDF ↗</a>' +
      "</div>" +
      '<div class="msg-toggle" role="tablist">' +
        '<button class="btn btn--sm" data-view="reader" aria-pressed="true">Conversation</button>' +
        '<button class="btn btn--sm btn--ghost" data-view="compare" aria-pressed="false">Compare OCR</button>' +
      "</div>";
    root.appendChild(h);
    h.querySelectorAll(".msg-toggle button").forEach(function (b) {
      b.addEventListener("click", function () { setView(b.getAttribute("data-view")); });
    });
  }

  function bubble(m, isTail, isNewGroup) {
    // Side is driven by sent/received (reliable) — sent = Fauci's device = right —
    // falling back to the participant map only when direction is unknown.
    var side = m.dir === "sent" ? "right"
      : m.dir === "received" ? "left"
      : ((data.participants[m.from] || {}).side === "right" ? "right" : "left");
    var cls = "msg msg--" + side + (isTail ? " is-tail" : "") + (isNewGroup ? " is-newgroup" : "");
    var thumb = "assets/pages/" + part + "/p" + pad4(m.page) + "-thumb.png";
    var photo = m.photo
      ? '<a class="msg__photo" href="' + esc(thumb) + '" target="_blank" rel="noopener" title="Open the image (page ' + m.page + ')">' +
          '<img loading="lazy" src="' + esc(thumb) + '" alt="Image attachment" onerror="this.closest(\'.msg__photo\').remove()"></a>'
      : "";
    return '<div class="' + cls + '" title="' + esc(m.from) + " · " + fmtTime(m.ts) + ' (page ' + m.page + ')">' +
      '<div class="msg__bubble">' + (m.text ? esc(m.text) : "") + photo + "</div></div>";
  }

  function minutesBetween(a, b) { return (new Date(b) - new Date(a)) / 60000; }

  function renderReader() {
    var wrap = el("div", "thread");
    var msgs = data.messages, lastDate = null, lastTs = null, lastFrom = null;
    msgs.forEach(function (m, i) {
      var d = m.ts.slice(0, 10), newGroup = false;
      if (d !== lastDate) {
        wrap.appendChild(el("div", "thread__date",
          '<span class="thread__date-d">' + fmtDate(m.ts) + "</span> at " + fmtTime(m.ts)));
        lastDate = d; lastFrom = null; newGroup = true;
      } else {
        var gap = lastTs ? minutesBetween(lastTs, m.ts) : 0;
        if (gap > 45) { wrap.appendChild(el("div", "thread__time", fmtTime(m.ts))); newGroup = true; }
      }
      var next = msgs[i + 1];
      var sameNext = next && next.from === m.from && next.ts.slice(0, 10) === d &&
                     minutesBetween(m.ts, next.ts) <= 45;
      var b = el("div");
      b.innerHTML = bubble(m, !sameNext, newGroup || m.from !== lastFrom);
      wrap.appendChild(b.firstChild);
      lastTs = m.ts; lastFrom = m.from;
    });
    return wrap;
  }

  function renderCompare() {
    var wrap = el("div", "compare");
    var pages = [];
    data.messages.forEach(function (m) { if (pages.indexOf(m.page) < 0) pages.push(m.page); });
    var LIMIT = 10, truncated = pages.length > LIMIT;
    pages = pages.slice(0, LIMIT);
    if (truncated) wrap.appendChild(el("p", "section__sub", "OCR-quality sample — showing the first " + LIMIT + " pages."));
    pages.forEach(function (p) {
      var row = el("div", "compare__row");
      var mine = data.messages.filter(function (m) { return m.page === p; })
        .map(function (m) { return '<div class="cmp-msg"><b>' + esc(m.from) + ":</b> " + esc(m.text || "[photo]") + "</div>"; }).join("");
      row.innerHTML =
        '<div class="compare__col"><div class="compare__h mono">Page ' + p + " · scan</div>" +
          '<a href="' + esc(scan(part, p)) + '" target="_blank" rel="noopener"><img class="compare__scan" loading="lazy" src="' + esc(scan(part, p)) + '" alt="Scan of page ' + p + '" onerror="this.style.display=\'none\'"></a></div>' +
        '<div class="compare__col"><div class="compare__h mono">Raw Tesseract OCR</div><pre class="compare__raw" data-page="' + p + '">loading…</pre></div>' +
        '<div class="compare__col"><div class="compare__h mono">Vision OCR → messages</div><div class="compare__msgs">' + mine + "</div></div>";
      wrap.appendChild(row);
    });
    // fetch raw tesseract text per page
    wrap.querySelectorAll(".compare__raw").forEach(function (pre) {
      var p = pre.getAttribute("data-page");
      fetch("data/text/" + part + "/p" + pad4(p) + ".txt")
        .then(function (r) { return r.ok ? r.text() : "[not available]"; })
        .then(function (t) { pre.textContent = t.trim() || "[blank]"; })
        .catch(function () { pre.textContent = "[unavailable]"; });
    });
    return wrap;
  }

  var views = {};
  function setView(name) {
    Object.keys(views).forEach(function (k) { views[k].style.display = k === name ? "" : "none"; });
    root.querySelectorAll(".msg-toggle button").forEach(function (b) {
      var on = b.getAttribute("data-view") === name;
      b.setAttribute("aria-pressed", on ? "true" : "false");
      b.classList.toggle("btn--ghost", !on);
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    part = getParam("part") || "conrad-texts";
    root = document.getElementById("messages-root");
    fetch("data/messages/" + part + ".json")
      .then(function (r) { return r.json(); })
      .then(function (d) {
        data = d;
        document.title = data.title + " — The Fauci Records";
        renderHeader();
        views.reader = renderReader(); root.appendChild(views.reader);
        views.compare = renderCompare(); root.appendChild(views.compare);
        setView("reader");
      })
      .catch(function () {
        root.innerHTML = '<div class="exhibit-head"><a class="backlink" href="index.html">← All releases</a>' +
          '<h1 class="exhibit-title">Conversation not found</h1></div>';
      });
  });
})();
