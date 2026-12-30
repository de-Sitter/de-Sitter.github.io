/* Language switching, mobile navigation, and section highlighting. */
(function () {
  "use strict";

  var root = document.documentElement;
  var supported = ["zh", "en"];
  var metaNode = document.getElementById("site-meta");
  var meta = null;
  try { meta = metaNode ? JSON.parse(metaNode.textContent) : null; } catch (error) { meta = null; }

  var langButtons = Array.prototype.slice.call(document.querySelectorAll("[data-set-lang]"));
  var description = document.getElementById("meta-description");
  var ogTitle = document.getElementById("og-title");
  var ogDescription = document.getElementById("og-description");
  var ogLocale = document.getElementById("og-locale");

  function storageGet(key) {
    try { return window.localStorage.getItem(key); } catch (error) { return null; }
  }

  function storageSet(key, value) {
    try { window.localStorage.setItem(key, value); } catch (error) { /* storage unavailable */ }
  }

  function initialLanguage() {
    var query = null;
    try { query = new URLSearchParams(window.location.search).get("lang"); } catch (error) { query = null; }
    if (supported.indexOf(query) !== -1) return query;
    var saved = storageGet("site-language");
    if (supported.indexOf(saved) !== -1) return saved;
    return root.dataset.lang === "en" ? "en" : "zh";
  }

  function setLanguage(lang, options) {
    options = options || {};
    if (supported.indexOf(lang) === -1) lang = "zh";
    root.dataset.lang = lang;
    root.lang = lang === "zh" ? "zh-CN" : "en";

    langButtons.forEach(function (button) {
      button.setAttribute("aria-pressed", String(button.dataset.setLang === lang));
    });

    if (meta && meta[lang]) {
      document.title = meta[lang].title;
      if (description) description.setAttribute("content", meta[lang].description);
      if (ogTitle) ogTitle.setAttribute("content", meta[lang].title);
      if (ogDescription) ogDescription.setAttribute("content", meta[lang].description);
    }
    if (ogLocale) ogLocale.setAttribute("content", lang === "zh" ? "zh_CN" : "en_US");

    document.querySelectorAll("[data-aria-zh][data-aria-en]").forEach(function (el) {
      var value = el.getAttribute("data-aria-" + lang);
      if (value) el.setAttribute("aria-label", value);
    });
    document.querySelectorAll("[data-alt-zh][data-alt-en]").forEach(function (el) {
      var value = el.getAttribute("data-alt-" + lang);
      if (value) el.setAttribute("alt", value);
    });

    if (options.persist !== false) storageSet("site-language", lang);

    if (options.updateUrl !== false) {
      try {
        var url = new URL(window.location.href);
        if (lang === "en") url.searchParams.set("lang", "en");
        else url.searchParams.delete("lang");
        window.history.replaceState(window.history.state, "", url);
      } catch (error) { /* history may be unavailable on file:// */ }
    }
  }

  setLanguage(initialLanguage(), { persist: false, updateUrl: false });

  langButtons.forEach(function (button) {
    button.addEventListener("click", function () {
      setLanguage(button.dataset.setLang, { persist: true, updateUrl: true });
    });
  });

  /* Header, mobile navigation, and active section -------------------------- */
  var header = document.getElementById("site-header");
  var menuToggle = document.querySelector(".menu-toggle");
  var brand = document.querySelector(".brand");
  var navLinks = Array.prototype.slice.call(document.querySelectorAll("[data-nav]"));
  var sections = navLinks.map(function (link) {
    return document.getElementById(link.dataset.nav);
  }).filter(Boolean);

  function setMenu(open) {
    if (!header || !menuToggle) return;
    header.classList.toggle("nav-open", open);
    menuToggle.setAttribute("aria-expanded", String(open));
  }

  if (menuToggle) {
    menuToggle.addEventListener("click", function () {
      setMenu(!header.classList.contains("nav-open"));
    });
  }
  navLinks.forEach(function (link) {
    link.addEventListener("click", function () { setMenu(false); });
  });
  if (brand) brand.addEventListener("click", function () { setMenu(false); });

  document.addEventListener("click", function (event) {
    if (!header || !header.classList.contains("nav-open")) return;
    if (!header.contains(event.target)) setMenu(false);
  });

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape" && header && header.classList.contains("nav-open")) {
      setMenu(false);
      if (menuToggle) menuToggle.focus();
    }
  });

  var desktopQuery = window.matchMedia("(min-width: 901px)");
  function handleDesktopChange(event) { if (event.matches) setMenu(false); }
  if (desktopQuery.addEventListener) desktopQuery.addEventListener("change", handleDesktopChange);
  else if (desktopQuery.addListener) desktopQuery.addListener(handleDesktopChange);

  function updateActive() {
    var marker = window.scrollY + window.innerHeight * 0.36;
    var currentId = "";
    sections.forEach(function (section) {
      var top = section.getBoundingClientRect().top + window.scrollY;
      if (top <= marker) currentId = section.id;
    });
    if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4) {
      currentId = "contact";
    }
    navLinks.forEach(function (link) {
      var active = link.dataset.nav === currentId;
      link.classList.toggle("is-active", active);
      if (active) link.setAttribute("aria-current", "location");
      else link.removeAttribute("aria-current");
    });
  }

  var framePending = false;
  function onScroll() {
    if (header) header.classList.toggle("is-scrolled", window.scrollY > 10);
    if (framePending) return;
    framePending = true;
    window.requestAnimationFrame(function () {
      updateActive();
      framePending = false;
    });
  }

  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  window.addEventListener("hashchange", onScroll);
  if (header) header.classList.toggle("is-scrolled", window.scrollY > 10);
  updateActive();
})();
