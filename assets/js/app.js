/* app.js — site behaviour. Vanilla, no framework. */
(function () {
  "use strict";

  /* ---- Theme ---------------------------------------------------- */
  var root = document.documentElement;
  var THEME_KEY = "eaig-theme";
  function applyTheme(t) {
    root.setAttribute("data-theme", t);
    var btn = document.getElementById("theme-toggle");
    if (btn) {
      btn.textContent = t === "dark" ? "☀" : "☾";
      btn.setAttribute("aria-label", "Switch to " + (t === "dark" ? "light" : "dark") + " mode");
    }
    if (window.__eaigMermaidRetheme) window.__eaigMermaidRetheme(t);
  }
  var saved = null;
  try { saved = localStorage.getItem(THEME_KEY); } catch (e) {}
  var initial = saved || (window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
  applyTheme(initial);

  document.addEventListener("click", function (e) {
    var t = e.target.closest && e.target.closest("#theme-toggle");
    if (!t) return;
    var next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
    applyTheme(next);
    try { localStorage.setItem(THEME_KEY, next); } catch (err) {}
  });

  /* ---- Mobile sidebar ------------------------------------------- */
  var sidebar = document.querySelector(".sidebar");
  var scrim = document.querySelector(".scrim");
  document.addEventListener("click", function (e) {
    if (e.target.closest && e.target.closest("#menu-toggle")) {
      if (sidebar) sidebar.classList.toggle("open");
      if (scrim) scrim.classList.toggle("show");
    } else if (e.target.classList && e.target.classList.contains("scrim")) {
      sidebar && sidebar.classList.remove("open");
      scrim && scrim.classList.remove("show");
    }
  });

  /* ---- Collapsible nav parts (keep <details> in sync, remember) -- */
  var OPEN_KEY = "eaig-open-parts";
  var openSet = {};
  try { openSet = JSON.parse(localStorage.getItem(OPEN_KEY) || "{}"); } catch (e) {}
  document.querySelectorAll(".nav-part").forEach(function (d) {
    var id = d.getAttribute("data-part");
    if (openSet[id]) d.open = true;
    d.addEventListener("toggle", function () {
      openSet[id] = d.open;
      try { localStorage.setItem(OPEN_KEY, JSON.stringify(openSet)); } catch (e) {}
    });
  });

  /* ---- TOC scrollspy -------------------------------------------- */
  var tocLinks = Array.prototype.slice.call(document.querySelectorAll(".toc a[href^='#']"));
  if (tocLinks.length && "IntersectionObserver" in window) {
    var map = {};
    tocLinks.forEach(function (a) { map[a.getAttribute("href").slice(1)] = a; });
    var headings = document.querySelectorAll(".content h2[id], .content h3[id]");
    var seen = new Set();
    var obs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) seen.add(en.target.id); else seen.delete(en.target.id);
      });
      tocLinks.forEach(function (a) { a.classList.remove("active"); });
      var first = null;
      headings.forEach(function (h) { if (!first && seen.has(h.id)) first = h.id; });
      if (first && map[first]) map[first].classList.add("active");
    }, { rootMargin: "-64px 0px -70% 0px", threshold: 0 });
    headings.forEach(function (h) { obs.observe(h); });
  }

  /* ---- Progress tracking (cross-session) ------------------------ */
  var PROG_KEY = "eaig-progress";
  function getProgress() {
    try { return JSON.parse(localStorage.getItem(PROG_KEY) || "{}"); } catch (e) { return {}; }
  }
  function setProgress(p) { try { localStorage.setItem(PROG_KEY, JSON.stringify(p)); } catch (e) {} }

  function renderProgressBar() {
    var bar = document.querySelector(".progress-bar__fill");
    var label = document.querySelector(".progress-widget__count");
    if (!bar || !window.EAIG_CHAPTERS) return;
    var total = window.EAIG_CHAPTERS.length || 1;
    var done = 0, p = getProgress();
    window.EAIG_CHAPTERS.forEach(function (c) { if (p[c.slug]) done++; });
    bar.style.width = Math.round((done / total) * 100) + "%";
    if (label) label.textContent = done + " / " + total;
  }
  renderProgressBar();

  var readBtn = document.querySelector(".mark-read");
  if (readBtn) {
    var slug = readBtn.getAttribute("data-slug");
    var p = getProgress();
    function syncBtn() {
      if (p[slug]) { readBtn.classList.add("done"); readBtn.textContent = "✓ Marked as read"; }
      else { readBtn.classList.remove("done"); readBtn.textContent = "Mark chapter as read"; }
    }
    syncBtn();
    readBtn.addEventListener("click", function () {
      p = getProgress();
      if (p[slug]) delete p[slug]; else p[slug] = Date.now();
      setProgress(p); syncBtn(); renderProgressBar();
    });
  }
})();
