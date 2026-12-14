/* Slack-style chat reader. Loads data/chat/<id>.json (messages parsed from a
   released Slack export) and renders a grouped, color-coded conversation. */
(function () {
  "use strict";
  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }
  function getParam(name) {
    var m = new RegExp("[?&]" + name + "=([^&]+)").exec(window.location.search);
    return m ? decodeURIComponent(m[1]) : null;
  }
  var PALETTE = ["#1264a3", "#2eb67d", "#e01e5a", "#8a5cf5", "#d4820a", "#36c5f0"];
  var MONTHS = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];
  function tsOk(ts) { return /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}/.test(ts || ""); }
  function fmtDate(ts) { if (!tsOk(ts)) return ""; var d = ts.slice(0, 10).split("-"); return MONTHS[+d[1] - 1] + " " + (+d[2]) + ", " + d[0]; }
  function fmtTime(ts) { if (!tsOk(ts)) return ""; var t = ts.slice(11, 16).split(":"); var h = +t[0], ap = h < 12 ? "AM" : "PM"; h = h % 12 || 12; return h + ":" + t[1] + " " + ap; }
  function initials(n) { var p = (n || "?").trim().split(/\s+/); return ((p[0][0] || "") + (p[1] ? p[1][0] : "")).toUpperCase(); }

  document.addEventListener("DOMContentLoaded", function () {
    var id = getParam("id");
    var root = document.getElementById("chat-root");
    fetch("data/chat/" + id + ".json").then(function (r) { return r.json(); }).then(function (data) {
      document.title = data.title + " — The Fauci Records";
      var colorOf = {};
      data.participants.forEach(function (p, i) { colorOf[p] = PALETTE[i % PALETTE.length]; });

      var html = ['<div class="exhibit-head">' +
        '<a class="backlink" href="release.html?id=' + esc(data.slug) + '">← Back to the release</a>' +
        '<h1 class="exhibit-title">' + esc(data.title) + "</h1>" +
        '<p class="exhibit-summary">' + data.count.toLocaleString() + " messages among " +
          data.participants.map(esc).join(", ") + ", reconstructed from the released Slack export. " +
          "The original PDF on paul.senate.gov is authoritative.</p></div><div class=\"chat\">"];

      var lastDate = null, lastFrom = null;
      data.messages.forEach(function (m) {
        var valid = tsOk(m.ts), d = valid ? m.ts.slice(0, 10) : lastDate;
        if (valid && d !== lastDate) { html.push('<div class="chat__date">' + esc(fmtDate(m.ts)) + "</div>"); lastDate = d; lastFrom = null; }
        var isHead = m.from !== lastFrom;
        var color = colorOf[m.from] || "#555";
        html.push('<div class="chatmsg' + (isHead ? " chatmsg--head" : "") + '">' +
          (isHead
            ? '<div class="chat__avatar" style="background:' + color + '">' + esc(initials(m.from)) + "</div>"
            : '<div class="chat__avatar chat__avatar--blank"></div>') +
          '<div class="chat__body">' +
            (isHead ? '<div class="chat__meta"><span class="chat__name" style="color:' + color + '">' + esc(m.from) + "</span> " +
              '<span class="chat__time">' + esc(fmtTime(m.ts)) + "</span></div>" : "") +
            '<div class="chat__text">' + esc(m.text).replace(/\n/g, "<br>") + "</div>" +
          "</div></div>");
        lastFrom = m.from;
      });
      html.push("</div>");
      root.innerHTML = html.join("");
    }).catch(function () {
      root.innerHTML = '<div class="exhibit-head"><a class="backlink" href="index.html">← All releases</a>' +
        '<h1 class="exhibit-title">Conversation not found</h1></div>';
    });
  });
})();
