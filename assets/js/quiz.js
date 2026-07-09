/* quiz.js — renders an interactive quiz from a per-chapter JSON file */
(function () {
  "use strict";
  var mount = document.getElementById("quiz-mount");
  if (!mount) return;
  var slug = mount.getAttribute("data-quiz");
  var root = document.body.getAttribute("data-root") || "";
  if (!slug) return;

  fetch(root + "quizzes/" + slug + ".json")
    .then(function (r) { return r.json(); })
    .then(function (data) { build(data.questions || []); })
    .catch(function () { mount.innerHTML = '<p class="quiz__stem">Quiz could not be loaded.</p>'; });

  function build(questions) {
    var wrap = document.createElement("div");
    wrap.className = "quiz";
    questions.forEach(function (q, qi) {
      var card = document.createElement("div");
      card.className = "quiz__q";
      var stem = document.createElement("p");
      stem.className = "quiz__stem";
      stem.textContent = (qi + 1) + ". " + q.stem;
      card.appendChild(stem);

      var ul = document.createElement("ul");
      ul.className = "quiz__opts";
      var explained = false;
      q.options.forEach(function (opt, oi) {
        var li = document.createElement("li");
        li.className = "quiz__opt";
        li.textContent = opt;
        li.setAttribute("role", "button");
        li.setAttribute("tabindex", "0");
        function choose() {
          if (explained) return;
          explained = true;
          Array.prototype.forEach.call(ul.children, function (c, ci) {
            if (ci === q.answer) c.classList.add("correct");
            else if (ci === oi) c.classList.add("wrong");
          });
          ex.classList.add("show");
        }
        li.addEventListener("click", choose);
        li.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); choose(); } });
        ul.appendChild(li);
      });
      card.appendChild(ul);

      var ex = document.createElement("div");
      ex.className = "quiz__explain";
      ex.innerHTML = "<strong>Answer.</strong> " + (q.explanation || "");
      card.appendChild(ex);
      wrap.appendChild(card);
    });
    mount.innerHTML = "";
    mount.appendChild(wrap);
  }
})();
