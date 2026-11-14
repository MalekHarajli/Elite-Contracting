(function () {
  // Mobile nav
  var toggle = document.querySelector(".nav-toggle");
  var links = document.getElementById("nav-links");
  if (toggle && links) {
    toggle.addEventListener("click", function () {
      var open = links.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  // Floating call button appears after the hero
  var fab = document.querySelector(".fab");
  if (fab) {
    var onScroll = function () { fab.classList.toggle("show", window.scrollY > 520); };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  // Footer year
  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });

  // Reveal on scroll
  var els = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px" });
    els.forEach(function (el) { io.observe(el); });
  } else {
    els.forEach(function (el) { el.classList.add("in"); });
  }

  // Menu: highlight active category pill
  var pills = document.querySelectorAll(".menu-nav a");
  if (pills.length && "IntersectionObserver" in window) {
    var map = {};
    pills.forEach(function (a) { map[a.getAttribute("href").slice(1)] = a; });
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        pills.forEach(function (a) { a.classList.remove("active"); });
        var a = map[e.target.id];
        if (a) {
          a.classList.add("active");
          var ul = a.closest("ul"), r = a.getBoundingClientRect(), u = ul.getBoundingClientRect();
          ul.scrollTo({ left: ul.scrollLeft + r.left - u.left - (u.width - r.width) / 2, behavior: "smooth" });
        }
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    document.querySelectorAll(".menu-cat").forEach(function (s) { spy.observe(s); });
  }
})();
