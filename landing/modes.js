// Light, sepia or negative, shared by the front page and the book. The choice is remembered.
(function () {
  var KEY = "biocrash-mode";
  var NAMES = { light: "Light", sepia: "Sepia", negative: "Negative" };
  var root = document.documentElement;
  var home = new URL(".", document.currentScript.src).pathname; // "/biocrash/"
  var book = location.pathname.replace(/index\.html$/, "") !== home;

  var mode = localStorage.getItem(KEY);
  if (!NAMES[mode]) mode = matchMedia("(prefers-color-scheme: dark)").matches ? "negative" : "light";
  root.dataset.mode = mode;

  // MyST has its own light and dark switch. Set it to match before the page is drawn.
  if (book) {
    var theme = mode === "negative" ? "dark" : "light";
    localStorage.setItem("myst:theme", theme);
    root.classList.remove("light", "dark");
    root.classList.add(theme);
  }

  function press(box) {
    box.querySelectorAll("button").forEach(function (button) {
      button.setAttribute("aria-pressed", String(button.value === mode));
    });
  }

  function choose(value) {
    mode = value;
    localStorage.setItem(KEY, mode);
    root.dataset.mode = mode;
    var toggle = document.querySelector(".myst-theme-button");
    if (toggle && root.classList.contains("dark") !== (mode === "negative")) toggle.click();
    document.querySelectorAll(".modes").forEach(press);
  }

  function wire(box) {
    Object.keys(NAMES).forEach(function (value) {
      var button = document.createElement("button");
      button.type = "button";
      button.value = value;
      button.textContent = NAMES[value];
      button.addEventListener("click", function () { choose(value); });
      box.appendChild(button);
    });
    press(box);
  }

  // The book is drawn by React, which objects to extra elements until it has taken over the page.
  function ready(element) {
    return Object.keys(element).some(function (key) { return key.indexOf("__reactProps") === 0; });
  }

  function addToBook() {
    if (document.querySelector(".modes")) return;
    var bar = document.querySelector(".myst-top-nav-bar");
    if (!bar || !ready(bar)) return;
    var box = document.createElement("div");
    box.className = "modes";
    box.setAttribute("role", "group");
    box.setAttribute("aria-label", "Colours");
    wire(box);
    bar.lastElementChild.appendChild(box);
  }

  if (!book) {
    document.addEventListener("DOMContentLoaded", function () { wire(document.querySelector(".modes")); });
    return;
  }

  // Keep the buttons there as pages change. Check for a while too, in case React is slow to start.
  new MutationObserver(addToBook).observe(root, { childList: true, subtree: true });
  var tries = 0;
  var timer = setInterval(function () {
    addToBook();
    if (document.querySelector(".modes") || ++tries > 100) clearInterval(timer);
  }, 100);

  // Links to the front page need a full page load, or MyST would show its own stand-in page.
  document.addEventListener("click", function (event) {
    var link = event.target.closest && event.target.closest("a[href]");
    if (!link || event.ctrlKey || event.metaKey || event.shiftKey || event.button !== 0) return;
    var url = new URL(link.href);
    if (url.origin === location.origin && (url.pathname === home || url.pathname + "/" === home)) {
      event.preventDefault();
      event.stopPropagation();
      location.assign(home);
    }
  }, true);
})();
