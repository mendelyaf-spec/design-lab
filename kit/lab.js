/* Design lab kit: shared parts of a lab page in any project.
   - The lab strip: back to the hub, the options of this page, colour scheme, motion speed, greyscale, Why.
   - Options in the address (?o=B, or ?o=A,C when several may be on at once), so a link shows exactly what was seen.
   - ?pal=<palette>, ?k=<speed>, ?grey=1, ?still=1 and ?frame=1 (no strip: how one lab page shows another) also work in the address.
   - The Why drawer: the research behind each option and the rules (RULES.md) it passes and fails.
   Nothing here saves anything to the project. Palette and speed are remembered in this browser only.

   Use:
     Lab.page({ title: "Opening a source", hub: "./",
       options: [{id:"A", label:"Beside"}, {id:"B", label:"Over"}, {id:"T", label:"Today"}], multi: false, default: "A",
       onOption(ids) { ...draw... },
       why: { A: { h: "Beside", p: "…", src: [["Sefaria", "https://…"]], rules: [["B1 opens beside, words stay", "pass"]] }, … } });
*/
(function () {
  "use strict";
  const doc = document, root = doc.documentElement;
  const Lab = (window.Lab = { k: 1 });
  const $ = (s, r) => (r || doc).querySelector(s);
  const $$ = (s, r) => Array.from((r || doc).querySelectorAll(s));
  const q = new URLSearchParams(location.search);
  const reduce = matchMedia("(prefers-reduced-motion: reduce)");
  const store = {
    get(k, d) { try { const v = localStorage.getItem(k); return v == null ? d : v; } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch (e) { /* private window */ } },
  };
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  function h(tag, attrs, ...kids) {
    const n = doc.createElement(tag);
    for (const k in attrs || {}) {
      const v = attrs[k];
      if (v == null || v === false) continue;
      if (k === "text") n.textContent = v;
      else if (k === "html") n.innerHTML = v;
      else if (k.startsWith("on")) n.addEventListener(k.slice(2), v);
      else n.setAttribute(k, v === true ? "" : v);
    }
    kids.flat().forEach((c) => c != null && n.append(c.nodeType ? c : doc.createTextNode(c)));
    return n;
  }
  Lab.h = h; Lab.$ = $; Lab.$$ = $$; Lab.esc = esc; Lab.store = store;

  /* ---------- palettes, speed, greyscale ---------- */
  Lab.PALS = [["martinez", "Martinez (measured)"], ["volume", "Volume"], ["lapis", "Lapis and vellum"], ["wool", "Oil and wool"],
    ["bound", "Bound"], ["tallit", "Tallit"], ["paper", "Warm paper"]];
  Lab.setPal = function (p, quiet) {
    if (!Lab.PALS.some((x) => x[0] === p)) p = "martinez";
    root.dataset.pal = p; if (!quiet) store.set("lab-pal", p);
    $$(".lab-strip select[data-pal-sel]").forEach((s) => (s.value = p));
    doc.dispatchEvent(new CustomEvent("lab-pal", { detail: p }));
  };
  const SPEEDS = [["0.55", "Quick"], ["1", "Normal"], ["3.2", "Slow"]];
  Lab.setSpeed = function (k) {
    if (!SPEEDS.some((x) => x[0] === String(k))) k = "1";
    Lab.k = +k; root.style.setProperty("--k", k); store.set("lab-k", k);
    $$(".lab-strip [data-k]").forEach((b) => b.setAttribute("aria-pressed", b.dataset.k === String(k)));
  };
  Lab.ms = (n) => (reduce.matches || root.classList.contains("still") ? 1 : n * Lab.k);
  if (!root.dataset.pal) Lab.setPal(q.get("pal") || store.get("lab-pal", "martinez"), !!q.get("pal"));
  Lab.k = +(q.get("k") || store.get("lab-k", "1")) || 1; root.style.setProperty("--k", Lab.k);
  if (q.get("grey") === "1") root.classList.add("grey");
  if (q.get("still") === "1") root.classList.add("still");
  if (q.get("frame") === "1") root.classList.add("framed");

  /* ---------- motion helpers ---------- */
  // One change of the page, carried by the browser where it can (View Transitions), plain where it cannot.
  Lab.vt = function (update) {
    if (!doc.startViewTransition || reduce.matches || root.classList.contains("still")) { update(); return Promise.resolve(); }
    try { return doc.startViewTransition(update).finished.catch(() => {}); } catch (e) { update(); return Promise.resolve(); }
  };
  // First-Last-Invert-Play: the node is already where it ends; play it from the rect it started at.
  Lab.flip = function (node, from, o) {
    o = o || {};
    const to = node.getBoundingClientRect();
    if (!to.width || !to.height) return null;
    return node.animate([{ transformOrigin: "0 0", transform: `translate(${from.left - to.left}px,${from.top - to.top}px) scale(${from.width / to.width},${from.height / to.height})` },
      { transformOrigin: "0 0", transform: "none" }], { duration: Lab.ms(o.d || 450), easing: "cubic-bezier(.32,.72,0,1)", fill: "backwards" });
  };
  Lab.fade = (node, o) => node.animate([{ opacity: 0, transform: (o && o.y) ? `translateY(${o.y}px)` : "none" }, { opacity: 1, transform: "none" }],
    { duration: Lab.ms((o && o.d) || 200), easing: "cubic-bezier(.22,1,.36,1)", fill: "backwards" });
  Lab.toast = function (text, ms) {
    $$(".lab-toast").forEach((t) => t.remove());
    const t = h("div", { class: "lab-toast", role: "status", text }); doc.body.append(t);
    setTimeout(() => t.remove(), ms || 3200);
  };

  /* ---------- options in the address ---------- */
  function readOpts(o) {
    const ids = o.options.map((x) => x.id);
    let on = (q.get("o") || "").split(",").filter((x) => ids.includes(x));
    if (!on.length) on = [o.default || ids[0]];
    if (!o.multi) on = on.slice(0, 1);
    return on;
  }
  function writeOpts(on) {
    const u = new URL(location.href);
    u.searchParams.set("o", on.join(","));
    history.replaceState(history.state, "", u);   // a choice of option is not a step to go Back through
  }

  /* ---------- the page ---------- */
  Lab.page = function (o) {
    o = o || {};
    o.options = o.options || [];
    const s = h("div", { class: "lab-strip", role: "toolbar", "aria-label": "Design lab controls" });
    s.append(h("a", { href: o.hub || "./", text: "‹ Lab" }), h("span", { class: "here", text: o.title || doc.title }));
    let on = o.options.length ? readOpts(o) : [];
    if (o.options.length) {
      const g = h("span", { class: "lab-g", role: "group", "aria-label": o.multi ? "Options (several at once)" : "Options" });
      g.append(h("span", { class: "lab-l", text: o.multi ? "Options (any)" : "Option" }));
      o.options.forEach((x) => g.append(h("button", {
        type: "button", "data-opt": x.id, class: x.chosen ? "chosen" : null, title: x.chosen ? "Chosen" : null,
        "aria-pressed": String(on.includes(x.id)), text: x.label,
        onclick: () => {
          if (o.multi) on = on.includes(x.id) ? on.filter((i) => i !== x.id) : on.concat(x.id);
          else on = [x.id];
          $$("[data-opt]", g).forEach((b) => b.setAttribute("aria-pressed", String(on.includes(b.dataset.opt))));
          writeOpts(on); Lab.on = on;
          Lab.vt(() => o.onOption && o.onOption(on.slice()));
          if ($(".lab-why.open")) Lab.why(o);
        },
      })));
      s.append(g);
    }
    s.append(h("span", { class: "sp" }));
    if (o.pals !== false) {
      const sel = h("select", { "data-pal-sel": "", "aria-label": "Colour scheme", onchange: (e) => Lab.setPal(e.target.value) });
      Lab.PALS.forEach(([id, label]) => sel.append(h("option", { value: id, text: label })));
      sel.value = root.dataset.pal;
      s.append(h("span", { class: "lab-g" }, h("span", { class: "lab-l", text: "Colour" }), sel));
    }
    const mg = h("span", { class: "lab-g" }, h("span", { class: "lab-l", text: "Motion" }));
    SPEEDS.forEach(([k, label]) => mg.append(h("button", { type: "button", "data-k": k, "aria-pressed": String(String(Lab.k) === k), text: label, onclick: () => Lab.setSpeed(k) })));
    s.append(mg);
    const tg = h("span", { class: "lab-g" });
    tg.append(h("button", { type: "button", "aria-pressed": String(root.classList.contains("grey")), text: "Grey", title: "See it in greyscale: the light and dark pattern must hold on its own",
      onclick: (e) => { const g = root.classList.toggle("grey"); e.currentTarget.setAttribute("aria-pressed", String(g)); } }));
    if (o.why) tg.append(h("button", { type: "button", text: "Why", onclick: () => Lab.why(o, true) }));
    s.append(tg);
    doc.body.prepend(s);
    Lab.on = on;
    if (o.onOption && on.length) o.onOption(on.slice());
    return Lab;
  };

  /* ---------- the Why drawer ---------- */
  // o.why: { intro, <option id>: {h, p, src:[[title,url]], rules:[[text,"pass"|"fail"|"eye"]]} }; shows the options that are on.
  Lab.why = function (o, toggle) {
    let w = $(".lab-why");
    if (!w) {
      w = h("aside", { class: "lab-why", "aria-label": "Why" }); doc.body.append(w);
      doc.addEventListener("keydown", (e) => { if (e.key === "Escape") w.classList.remove("open"); });
    }
    const why = o.why || {};
    const ids = (Lab.on && Lab.on.length ? Lab.on : Object.keys(why).filter((k) => k !== "intro"));
    let html = '<button class="x" type="button" aria-label="Close">×</button><h2>Why</h2>' + (why.intro ? "<p>" + why.intro + "</p>" : "");
    ids.forEach((id) => {
      const it = why[id]; if (!it) return;
      html += "<h3>" + esc(it.h || id) + "</h3>" + (it.p ? "<p>" + it.p + "</p>" : "");
      if (it.rules && it.rules.length) html += '<ul class="rules">' + it.rules.map(([t, r]) => '<li class="' + esc(r) + '">' + esc(t) + "</li>").join("") + "</ul>";
      if (it.src) html += '<p class="src">' + it.src.map(([t, u]) => u ? '<a href="' + esc(u) + '" target="_blank" rel="noopener">' + esc(t) + "</a>" : esc(t)).join(", ") + "</p>";
    });
    w.innerHTML = html;
    $(".x", w).onclick = () => w.classList.remove("open");
    if (toggle) requestAnimationFrame(() => w.classList.toggle("open"));
  };

  /* ---------- measuring helpers a page can show ---------- */
  Lab.ratio = (a, b) => { const big = Math.max(a, b), small = Math.max(1, Math.min(a, b)); return "1 : " + (big / small).toFixed(1); };
  // The top of an element relative to the window: used to prove "what you came from does not move".
  Lab.top = (el) => Math.round(el.getBoundingClientRect().top);
})();
