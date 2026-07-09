/* mermaid-loader.js — render diagrams client-side, kept in sync with theme */
import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";

const themeFor = () =>
  document.documentElement.getAttribute("data-theme") === "dark" ? "dark" : "neutral";

function cacheSources() {
  document.querySelectorAll("pre.mermaid").forEach((el) => {
    if (!el.dataset.src) el.dataset.src = el.textContent;
  });
}

async function render() {
  cacheSources();
  document.querySelectorAll("pre.mermaid").forEach((el) => {
    el.removeAttribute("data-processed");
    el.innerHTML = el.dataset.src;
  });
  mermaid.initialize({
    startOnLoad: false,
    theme: themeFor(),
    securityLevel: "strict",
    flowchart: { useMaxWidth: true, htmlLabels: true, curve: "basis" },
    fontFamily: "IBM Plex Sans, system-ui, sans-serif",
  });
  try {
    await mermaid.run({ querySelector: "pre.mermaid" });
  } catch (e) {
    console.error("Mermaid render error:", e);
  }
}

// app.js calls this after a theme switch
window.__eaigMermaidRetheme = () => render();
render();
