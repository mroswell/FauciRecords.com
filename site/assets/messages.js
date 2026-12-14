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
  function tsOk(ts) { return /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}/.test(ts || ""); }
  function fmtDate(ts) {
    if (!tsOk(ts)) return "";
    var d = ts.slice(0, 10).split("-"); return MONTHS[+d[1] - 1] + " " + (+d[2]) + ", " + d[0];
  }
  function fmtTime(ts) {
    if (!tsOk(ts)) return "";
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
      "</div>";
    root.appendChild(h);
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
      var valid = tsOk(m.ts);
      var d = valid ? m.ts.slice(0, 10) : lastDate;   // no timestamp -> stay in current day group
      var newGroup = false;
      if (valid && d !== lastDate) {
        wrap.appendChild(el("div", "thread__date",
          '<span class="thread__date-d">' + fmtDate(m.ts) + "</span> at " + fmtTime(m.ts)));
        lastDate = d; lastFrom = null; newGroup = true;
      } else if (valid && lastTs && minutesBetween(lastTs, m.ts) > 45) {
        wrap.appendChild(el("div", "thread__time", fmtTime(m.ts))); newGroup = true;
      }
      var next = msgs[i + 1];
      var sameNext = next && next.from === m.from;
      if (sameNext && valid && tsOk(next.ts) &&
          (next.ts.slice(0, 10) !== d || minutesBetween(m.ts, next.ts) > 45)) sameNext = false;
      var b = el("div");
      b.innerHTML = bubble(m, !sameNext, newGroup || m.from !== lastFrom);
      wrap.appendChild(b.firstChild);
      if (valid) lastTs = m.ts;
      lastFrom = m.from;
    });
    return wrap;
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
        root.appendChild(renderReader());
      })
      .catch(function () {
        root.innerHTML = '<div class="exhibit-head"><a class="backlink" href="index.html">← All releases</a>' +
          '<h1 class="exhibit-title">Conversation not found</h1></div>';
      });
  });
})();
