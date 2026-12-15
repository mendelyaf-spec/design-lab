// A still page measured (RULES.md D), at computer and phone width. Reports:
//   - the type sizes used on the first screen, and whether they make clear steps (no runs of near-equal sizes),
//   - the reading column: its width in em, body size and line height (34 to 41 em; 17 to 20 px; 1.5 to 1.65),
//   - the corner radii used (one family: a few related values),
//   - how many boxes (a border or a shadow) and how many 1 px lines are on the first screen,
//   - text cut short with "…" by the layout (roughness only from content).
//
//   node tools/still-check.cjs http://127.0.0.1:8000/lab/example.html [--reading ".reading"]
const { WIDTHS, launch, args, open } = require("./lib.cjs");

(async () => {
  const a = args(process.argv.slice(2));
  const url = a._[0], readSel = (a.reading && a.reading[0]) || "p, li";
  if (!url) { console.log("usage: node tools/still-check.cjs <address> [--reading <selector>]"); process.exit(2); }
  const b = await launch();
  for (const [label, opts] of Object.entries(WIDTHS)) {
    const ctx = await b.newContext(Object.assign({ reducedMotion: "reduce" }, opts));
    const r = await open(ctx, url);
    const m = await r.p.evaluate((readSel) => {
      const H = innerHeight, W = innerWidth;
      const seen = (el) => { const b = el.getBoundingClientRect(); const cs = getComputedStyle(el); return b.width > 0 && b.height > 0 && b.top < H && b.bottom > 0 && cs.visibility !== "hidden" && cs.display !== "none" && !el.closest(".lab-strip,.lab-why"); };
      const all = Array.from(document.querySelectorAll("body *")).filter(seen);
      const sizes = {};
      all.forEach((el) => { const own = Array.from(el.childNodes).some((n) => n.nodeType === 3 && n.textContent.trim()); if (own) { const s = Math.round(parseFloat(getComputedStyle(el).fontSize) * 2) / 2; sizes[s] = (sizes[s] || 0) + 1; } });
      const radii = {};
      let boxes = 0, lines = 0, cut = 0;
      all.forEach((el) => {
        const cs = getComputedStyle(el);
        const rad = parseFloat(cs.borderTopLeftRadius); if (rad && rad < 999) radii[Math.round(rad)] = (radii[Math.round(rad)] || 0) + 1;
        const bw = ["Top", "Right", "Bottom", "Left"].map((s) => parseFloat(cs["border" + s + "Width"]) || 0);
        if (bw.filter((x) => x > 0).length >= 3 || cs.boxShadow !== "none") boxes++;
        bw.forEach((x) => { if (x > 0 && x <= 1) lines++; });
        if (cs.textOverflow === "ellipsis" && el.scrollWidth > el.clientWidth) cut++;
      });
      let best = null;
      document.querySelectorAll(readSel).forEach((n) => {
        if (n.closest(".lab-strip,.lab-why")) return;
        const b = n.getBoundingClientRect(), cs = getComputedStyle(n), fs = parseFloat(cs.fontSize);
        const w = b.width - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
        const len = n.textContent.trim().length;
        if (b.width && len > 80 && (!best || len > best.chars)) best = { em: +(w / fs).toFixed(1), size: fs, lh: +(parseFloat(cs.lineHeight) / fs).toFixed(2), chars: len };
      });
      return { W, sizes, radii, boxes, lines, cut, reading: best };
    }, readSel);
    const S = Object.keys(m.sizes).map(Number).sort((x, y) => x - y);
    const near = [];
    for (let i = 1; i < S.length; i++) if (S[i] / S[i - 1] < 1.12) near.push(S[i - 1] + "/" + S[i]);
    console.log(label + " (" + m.W + " px wide):");
    console.log("  type sizes on the first screen: " + S.map((s) => s + "px×" + m.sizes[s]).join(", "));
    console.log("  " + S.length + " sizes" + (S.length > 7 ? " ✗ (too many: aim for 5 to 7)" : " ✓") + (near.length ? "; near-equal pairs ✗: " + near.join(", ") : "; clear steps ✓"));
    if (m.reading) {
      const R = m.reading, w = label === "phone" ? true : R.em >= 34 && R.em <= 41;
      console.log("  reading column: " + R.em + " em " + (w ? "✓" : "✗ (34 to 41)") + ", body " + R.size + " px " + (R.size >= 17 && R.size <= 20 ? "✓" : "✗ (17 to 20)") + ", line height " + R.lh + " " + (R.lh >= 1.5 && R.lh <= 1.65 ? "✓" : "✗ (1.5 to 1.65)"));
    } else console.log("  reading column: none found (pass --reading <selector>)");
    const rad = Object.keys(m.radii).map(Number).sort((x, y) => x - y);
    console.log("  corner radii: " + (rad.join(", ") || "none") + (rad.length > 4 ? " ✗ (one family: a few related values)" : " ✓"));
    console.log("  boxes on the first screen: " + m.boxes + "; 1 px lines: " + m.lines + "; text cut with …: " + m.cut + (m.cut ? " ✗" : " ✓"));
    if (r.errs.length) console.log("  errors: " + r.errs.join(" | "));
    await ctx.close();
  }
  await b.close();
})();
