/* Bridge szabályok – honlap viselkedés (összecsukás, linkek, keresés, gyors navigáció). */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var store = {
    get: function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) { /* file:// vagy privát mód */ } }
  };
  var main = $("#main");

  /* ---------- téma ---------- */
  var root = document.documentElement;
  var theme = store.get("bridge-theme") ||
    (window.matchMedia && matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
  root.setAttribute("data-theme", theme);

  /* ---------- összecsukás ---------- */
  function setOpen(sec, open) {
    if (!sec) return;
    sec.classList.toggle("closed", !open);
    var btn = sec.querySelector(":scope > .sh > .tog");
    var body = sec.querySelector(":scope > .sb");
    if (btn) btn.setAttribute("aria-expanded", open ? "true" : "false");
    if (body) {
      if (open) body.removeAttribute("hidden");
      else body.setAttribute("hidden", "until-found");
    }
  }
  function openAncestors(el) {
    var s = el.closest ? el.closest("section.closed") : null;
    while (s) {
      setOpen(s, true);
      s = s.parentElement ? s.parentElement.closest("section.closed") : null;
    }
  }
  main.addEventListener("click", function (e) {
    var t = e.target.closest(".tog");
    if (!t) return;
    var sec = t.closest("section");
    setOpen(sec, sec.classList.contains("closed"));
  });
  // böngészős „Keresés az oldalon” (Ctrl+F) kinyitja a rejtett részt
  document.addEventListener("beforematch", function (e) {
    var sec = e.target.closest("section");
    if (sec) setOpen(sec, true);
    openAncestors(e.target);
  }, true);

  /* ---------- belső linkek ---------- */
  function flash(el) {
    el.classList.remove("flash");
    void el.offsetWidth;
    el.classList.add("flash");
  }
  function reveal(id, smooth, push) {
    var el = document.getElementById(id);
    if (!el) return false;
    openAncestors(el);
    var sec = el.matches("h2, h3") ? el.closest("section") : null;
    if (sec) setOpen(sec, true);
    if (push) history.pushState(null, "", "#" + encodeURIComponent(id));
    // azonnali görgetés: a simított görgetés hosszú ugrásnál pontatlan
    el.scrollIntoView({ block: "start" });
    flash(el.classList.contains("anchor") ? (el.nextElementSibling || el) : el);
    return true;
  }
  function hashId() {
    var h = location.hash.slice(1);
    try { return decodeURIComponent(h); } catch (e) { return h; }
  }
  document.addEventListener("click", function (e) {
    var a = e.target.closest('a[href^="#"]');
    if (!a) return;
    var id = a.getAttribute("href").slice(1);
    if (!id) { // a márka: vissza a tetejére
      e.preventDefault(); history.pushState(null, "", location.pathname + location.search);
      window.scrollTo({ top: 0, behavior: "smooth" }); closeOverlays(); return;
    }
    try { id = decodeURIComponent(id); } catch (err) { /* marad */ }
    if (reveal(id, true, true)) {
      e.preventDefault();
      closeOverlays();
    }
  });
  window.addEventListener("hashchange", function () { reveal(hashId(), false, false); });
  window.addEventListener("popstate", function () { if (location.hash) reveal(hashId(), false, false); });
  window.addEventListener("beforeprint", function () { $$("section.closed").forEach(function (s) { setOpen(s, true); }); });

  /* ---------- tartalomjegyzék (mobilon fiók) ---------- */
  var toc = $("#toc"), scrim = $("#scrim"), btnToc = $("#btn-toc");
  function tocOpen(open) {
    toc.classList.toggle("open", open);
    scrim.hidden = !open;
    btnToc.setAttribute("aria-expanded", open ? "true" : "false");
  }
  btnToc.addEventListener("click", function () { tocOpen(!toc.classList.contains("open")); });
  $("#btn-toc-close").addEventListener("click", function () { tocOpen(false); });
  scrim.addEventListener("click", function () { tocOpen(false); });

  // aktív fejezet kiemelése
  var heads = $$("main [id]").filter(function (h) { return /^H[123]$/.test(h.tagName); });
  var tocItems = {};
  $$("#toc li[data-toc]").forEach(function (li) { tocItems[li.getAttribute("data-toc")] = li; });
  var lastActive = null, ticking = false;
  function spy() {
    ticking = false;
    var cur = null;
    for (var i = 0; i < heads.length; i++) {
      var h = heads[i];
      if (h.closest(".sb[hidden]") || h.getClientRects().length === 0) continue;
      if (h.getBoundingClientRect().top < 120) cur = h; else break;
    }
    var li = cur ? tocItems[cur.id] : null;
    if (li === lastActive) return;
    $$("#toc li.active, #toc li.open").forEach(function (x) { x.classList.remove("active", "open"); });
    lastActive = li;
    if (!li) return;
    li.classList.add("active");
    var p = li;
    while (p && p !== toc) { if (p.tagName === "LI") p.classList.add("open"); p = p.parentElement; }
    if (window.innerWidth >= 1024) {
      var r = li.getBoundingClientRect(), tr = toc.getBoundingClientRect();
      if (r.top < tr.top + 40 || r.bottom > tr.bottom - 40) toc.scrollTop += r.top - tr.top - tr.height / 3;
    }
  }
  var fabTop = $("#fab-top");
  window.addEventListener("scroll", function () {
    fabTop.hidden = window.scrollY < 700;
    if (!ticking) { ticking = true; requestAnimationFrame(spy); }
  }, { passive: true });
  fabTop.addEventListener("click", function () { window.scrollTo({ top: 0, behavior: "smooth" }); });

  /* ---------- gyors navigáció párbeszédablak ---------- */
  var dlg = $("#quickdlg"), quick = $("section.quick");
  if (quick) {
    var qb = $("#quickbody");
    $$(":scope > *", quick).forEach(function (n) {
      if (n.tagName === "H2" || n.classList.contains("anchor")) return;
      var c = n.cloneNode(true);
      $$("[id]", c).forEach(function (x) { x.removeAttribute("id"); });
      qb.appendChild(c);
    });
  }
  function openQuick() {
    if (dlg.showModal) dlg.showModal(); else reveal(quick.querySelector("h2").id, true, true);
  }
  $("#btn-quick").addEventListener("click", openQuick);
  $("#fab-quick").addEventListener("click", openQuick);
  $("#quick-close").addEventListener("click", function () { dlg.close(); });
  dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });

  function closeOverlays() {
    if (dlg.open) dlg.close();
    tocOpen(false);
    hideResults();
    menuOpen(false);
  }

  /* ---------- menü ---------- */
  var menu = $("#menu"), btnMenu = $("#btn-menu");
  function menuOpen(open) { menu.hidden = !open; btnMenu.setAttribute("aria-expanded", open ? "true" : "false"); }
  btnMenu.addEventListener("click", function (e) { e.stopPropagation(); menuOpen(menu.hidden); });
  document.addEventListener("click", function (e) { if (!e.target.closest(".menu-wrap")) menuOpen(false); });
  var chgBtn = $('[data-act="chg"]', menu);
  function setChg(on) {
    document.body.classList.toggle("hl-chg", on);
    chgBtn.setAttribute("aria-checked", on ? "true" : "false");
    store.set("bridge-chg", on ? "1" : "0");
  }
  setChg(store.get("bridge-chg") === "1");
  menu.addEventListener("click", function (e) {
    var b = e.target.closest("[data-act]");
    if (!b) return;
    var act = b.getAttribute("data-act");
    if (act === "open-all") $$("section.closed").forEach(function (s) { setOpen(s, true); });
    if (act === "close-all") $$("section.chap").forEach(function (s) { setOpen(s, false); });
    if (act === "chg") setChg(!document.body.classList.contains("hl-chg"));
    if (act === "theme") {
      theme = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", theme);
      store.set("bridge-theme", theme);
    }
    if (act !== "chg") menuOpen(false);
  });

  /* ---------- keresés ---------- */
  var q = $("#q"), results = $("#results"), rlist = $("#rlist");
  function norm(s) {
    return s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "")
      .replace(/[–—]/g, "-").replace(/️/g, "").replace(/\s+/g, " ");
  }
  var SUITS = { c: "♣", d: "♦", h: "♥", s: "♠" };
  function queryTokens(s) {
    return norm(s).trim().split(" ").filter(Boolean).map(function (t) {
      return t.replace(/(\d)([cdhs])(?![a-z])/g, function (m, d, x) { return d + SUITS[x]; });
    });
  }
  function ownText(el) {
    if (el.tagName !== "LI") return el.textContent;
    var t = "";
    el.childNodes.forEach(function (n) { if (n.nodeName !== "UL" && n.nodeName !== "OL") t += n.textContent; });
    return t;
  }
  function sectionPath(el) {
    var parts = [], s = el.closest("section");
    while (s) {
      var h = s.querySelector(":scope > h1, :scope > h2, :scope > h3, :scope > .sh");
      if (h) parts.unshift(h.textContent.replace(/#$/, "").trim());
      s = s.parentElement ? s.parentElement.closest("section") : null;
    }
    return parts.slice(-2).join(" › ");
  }
  var index = null;
  function buildIndex() {
    index = [];
    $$("main p, main li, main tbody tr, main h2, main h3, main h4, main pre, main .tile, main .qn-t").forEach(function (el) {
      if (el.closest('[data-sec="tartalomjegyzék"]') || el.closest(".chips") || el.closest(".hero")) return;
      if (el.tagName === "P" && el.closest("li")) return;
      var text = ownText(el).replace(/\s+/g, " ").trim();
      if (!text) return;
      index.push({ el: el, text: text, n: norm(text), head: /^H\d$/.test(el.tagName), path: null });
    });
  }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function colorSuits(s) {
    return s.replace(/[♥♦]/g, '<span class="s-r">$&</span>').replace(/[♠♣]/g, '<span class="s-b">$&</span>');
  }
  function snippet(e, toks) {
    var t = e.text, n = e.n, pos = n.indexOf(toks[0]);
    var start = Math.max(0, pos - 50), end = Math.min(t.length, Math.max(pos, 0) + 130);
    var s = (start > 0 ? "…" : "") + t.slice(start, end) + (end < t.length ? "…" : "");
    var ns = norm(s), out = "", i = 0;
    // kiemelés a normalizált szöveg alapján (az ékezetlenítés hosszőrző)
    var marks = [];
    toks.forEach(function (tk) {
      var from = 0, k;
      while (tk && (k = ns.indexOf(tk, from)) !== -1) { marks.push([k, k + tk.length]); from = k + tk.length; }
    });
    marks.sort(function (a, b) { return a[0] - b[0]; });
    marks.forEach(function (m) {
      if (m[0] < i) return;
      out += colorSuits(esc(s.slice(i, m[0]))) + "<mark>" + colorSuits(esc(s.slice(m[0], m[1]))) + "</mark>";
      i = m[1];
    });
    return out + colorSuits(esc(s.slice(i)));
  }
  var hits = [], sel = -1;
  function search() {
    var raw = q.value.trim();
    if (!index) buildIndex();
    rlist.innerHTML = "";
    sel = -1;
    if (raw.length < 2) { hits = []; return; }
    var toks = queryTokens(raw);
    hits = [];
    index.forEach(function (e) {
      var score = 0;
      for (var i = 0; i < toks.length; i++) {
        var p = e.n.indexOf(toks[i]);
        if (p === -1) return;
        score += 10 - Math.min(p, 200) / 25;
      }
      if (e.head) score += 30;
      if (e.n.length < 80) score += 3;
      hits.push({ e: e, s: score });
    });
    hits.sort(function (a, b) { return b.s - a.s; });
    hits = hits.slice(0, 40);
    if (!hits.length) {
      rlist.innerHTML = '<li class="empty">Nincs találat erre: „' + esc(raw) + "”</li>";
      return;
    }
    var frag = document.createDocumentFragment();
    hits.forEach(function (h, i) {
      if (h.e.path === null) h.e.path = sectionPath(h.e.el);
      var li = document.createElement("li"), a = document.createElement("a");
      a.href = "javascript:void 0";
      a.setAttribute("data-i", i);
      a.innerHTML = '<span class="rp">' + colorSuits(esc(h.e.path || "")) + '</span><span class="rs">' + snippet(h.e, toks) + "</span>";
      li.appendChild(a);
      frag.appendChild(li);
    });
    rlist.appendChild(frag);
  }
  function goHit(i) {
    var h = hits[i];
    if (!h) return;
    var el = h.e.el;
    openAncestors(el);
    if (/^H[23]$/.test(el.tagName)) setOpen(el.closest("section"), true);
    hideResults();
    q.blur();
    el.scrollIntoView({ block: "center" });
    flash(el);
  }
  function showResults() { results.hidden = false; }
  function hideResults() { results.hidden = true; }
  var timer;
  q.addEventListener("input", function () { clearTimeout(timer); timer = setTimeout(search, 120); showResults(); });
  q.addEventListener("focus", function () { showResults(); if (q.value && !rlist.children.length) search(); });
  q.addEventListener("keydown", function (e) {
    var links = $$("a", rlist);
    if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      e.preventDefault();
      if (!links.length) return;
      sel = (sel + (e.key === "ArrowDown" ? 1 : -1) + links.length) % links.length;
      links.forEach(function (a, i) { a.classList.toggle("sel", i === sel); });
      links[sel].scrollIntoView({ block: "nearest" });
    } else if (e.key === "Enter") {
      e.preventDefault();
      clearTimeout(timer); search();
      goHit(sel >= 0 ? sel : 0);
    } else if (e.key === "Escape") {
      hideResults(); q.blur();
    }
  });
  rlist.addEventListener("click", function (e) {
    var a = e.target.closest("a[data-i]");
    if (a) { e.preventDefault(); goHit(+a.getAttribute("data-i")); }
  });
  $(".suitbar").addEventListener("mousedown", function (e) { e.preventDefault(); }); // a fókusz maradjon a mezőben
  $(".suitbar").addEventListener("click", function (e) {
    var b = e.target.closest("[data-ins]");
    if (!b) return;
    var ins = b.getAttribute("data-ins"), s = q.selectionStart || q.value.length, en = q.selectionEnd || s;
    q.value = q.value.slice(0, s) + ins + q.value.slice(en);
    q.focus();
    q.setSelectionRange(s + ins.length, s + ins.length);
    q.dispatchEvent(new Event("input"));
  });
  document.addEventListener("click", function (e) {
    if (!e.target.closest(".results") && e.target !== q) hideResults();
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "/" && document.activeElement !== q && !e.ctrlKey && !e.metaKey) {
      e.preventDefault(); q.focus();
    } else if (e.key === "Escape") {
      menuOpen(false); tocOpen(false);
    }
  });

  /* ---------- induláskor ---------- */
  if (location.hash.length > 1) {
    reveal(hashId(), false, false);
    // a böngésző saját horgony-görgetése betöltéskor felülírhatja: még egyszer
    window.addEventListener("load", function () { reveal(hashId(), false, false); });
  }
  spy();
})();
