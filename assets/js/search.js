/* search.js — client-side search over the generated search-index.json */
(function () {
  "use strict";
  var input = document.getElementById("search-input");
  var out = document.getElementById("search-results");
  if (!input || !out) return;

  var idx = [];
  var loaded = false;
  var root = document.body.getAttribute("data-root") || "";

  function load() {
    if (loaded) return Promise.resolve();
    return fetch(root + "search-index.json")
      .then(function (r) { return r.json(); })
      .then(function (data) { idx = data; loaded = true; })
      .catch(function () { idx = []; loaded = true; });
  }

  function score(item, terms) {
    var hay = (item.title + " " + item.part + " " + item.text).toLowerCase();
    var s = 0;
    for (var i = 0; i < terms.length; i++) {
      if (!terms[i]) continue;
      if (item.title.toLowerCase().indexOf(terms[i]) !== -1) s += 5;
      var occ = hay.split(terms[i]).length - 1;
      s += occ;
    }
    return s;
  }

  function render(q) {
    var terms = q.toLowerCase().split(/\s+/).filter(Boolean);
    if (!terms.length) { out.classList.remove("open"); out.innerHTML = ""; return; }
    var ranked = idx.map(function (it) { return { it: it, s: score(it, terms) }; })
                    .filter(function (r) { return r.s > 0; })
                    .sort(function (a, b) { return b.s - a.s; })
                    .slice(0, 8);
    if (!ranked.length) { out.innerHTML = '<div class="empty">No matches for “' + q + '”.</div>'; out.classList.add("open"); return; }
    out.innerHTML = ranked.map(function (r) {
      return '<a href="' + root + r.it.url + '"><span class="hit-part">' + r.it.part + '</span><br>' + r.it.title + "</a>";
    }).join("");
    out.classList.add("open");
  }

  input.addEventListener("focus", load);
  input.addEventListener("input", function () { load().then(function () { render(input.value.trim()); }); });
  document.addEventListener("click", function (e) {
    if (!out.contains(e.target) && e.target !== input) out.classList.remove("open");
  });
  input.addEventListener("keydown", function (e) { if (e.key === "Escape") { input.value = ""; out.classList.remove("open"); } });
})();
