// Colour measured against Alexander's plates (RULES.md E), on a screenshot at computer and phone width, or on any picture.
// Works in OKLab (lightness L 0 to 1, chroma C). Reports the light and dark span, the hierarchy of areas, middle tones,
// mean chroma, pure white and black, the strongest colour's share, and the AI-default warning.
//
//   node tools/colour-check.cjs http://127.0.0.1:8000/lab/example.html
//   node tools/colour-check.cjs --image photo.jpg          (measure a photograph, a plate, a fabric: colour found on real material)
//   --json                                                  (print the numbers as JSON too)
const fs = require("fs");
const { WIDTHS, launch, args, open } = require("./lib.cjs");
const withParam = (u, k, v) => { const x = new URL(u); x.searchParams.set(k, v); return x.href; };

function measureInPage(dataUrl) {
  return new Promise((resolve) => {
    const img = new Image();
    img.onload = () => {
      const S = 2, w = Math.floor(img.width / S), hgt = Math.floor(img.height / S);
      const c = document.createElement("canvas"); c.width = w; c.height = hgt;
      const x = c.getContext("2d"); x.drawImage(img, 0, 0, w, hgt);
      const d = x.getImageData(0, 0, w, hgt).data;
      const lin = (v) => { v /= 255; return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
      const ok = (r, g, b) => {
        r = lin(r); g = lin(g); b = lin(b);
        const l = Math.cbrt(0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b), m = Math.cbrt(0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b), s = Math.cbrt(0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b);
        return [0.2104542553 * l + 0.793617785 * m - 0.0040720468 * s, 1.9779984951 * l - 2.428592205 * m + 0.4505937099 * s, 0.0259040371 * l + 0.7827717662 * m - 0.808675766 * s];
      };
      const N = w * hgt, Ls = new Float32Array(N); let sumC = 0, mid = 0, white = 0, black = 0;
      const bins = new Map();
      for (let i = 0, k = 0; i < d.length; i += 4, k++) {
        const r = d[i], g = d[i + 1], b = d[i + 2];
        const [L, A, B] = ok(r, g, b); const C = Math.hypot(A, B);
        Ls[k] = L; sumC += C; if (L >= 0.45 && L <= 0.72) mid++;
        if (r >= 253 && g >= 253 && b >= 253) white++; if (r <= 2 && g <= 2 && b <= 2) black++;
        const key = Math.round(L / 0.03) + "," + Math.round(A / 0.015) + "," + Math.round(B / 0.015);
        const e = bins.get(key); if (e) { e.n++; e.L += L; e.A += A; e.B += B; } else bins.set(key, { n: 1, L, A, B });
      }
      const sorted = Array.from(Ls).sort((p, q) => p - q);
      const pct = (p) => sorted[Math.min(N - 1, Math.floor(p * N))];
      // fields: from the largest bin down, each gathers every bin within a just-visible step (OKLab distance 0.06) of it
      const list = Array.from(bins.values()).map((e) => ({ n: e.n, L: e.L / e.n, A: e.A / e.n, B: e.B / e.n })).sort((p, q) => q.n - p.n);
      const used = new Array(list.length).fill(false), fields = [];
      for (let i = 0; i < list.length; i++) {
        if (used[i]) continue; const s = list[i]; const f = { n: 0, L: 0, A: 0, B: 0 };
        for (let j = i; j < list.length; j++) { if (used[j]) continue; const t = list[j]; if (Math.hypot(t.L - s.L, t.A - s.A, t.B - s.B) <= 0.06) { used[j] = true; f.n += t.n; f.L += t.L * t.n; f.A += t.A * t.n; f.B += t.B * t.n; } }
        f.L /= f.n; f.A /= f.n; f.B /= f.n; f.share = f.n / N; f.C = Math.hypot(f.A, f.B); f.h = (Math.atan2(f.B, f.A) * 180 / Math.PI + 360) % 360; fields.push(f);
      }
      fields.sort((p, q) => q.share - p.share);
      const toHex = (f) => { // OKLab back to sRGB for reading
        const l = Math.pow(f.L + 0.3963377774 * f.A + 0.2158037573 * f.B, 3), m = Math.pow(f.L - 0.1055613458 * f.A - 0.0638541728 * f.B, 3), s = Math.pow(f.L - 0.0894841775 * f.A - 1.291485548 * f.B, 3);
        const rgb = [4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s, -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s, -0.0041960863 * l - 0.7034186147 * m + 1.707614701 * s];
        return "#" + rgb.map((v) => { v = v <= 0.0031308 ? 12.92 * v : 1.055 * Math.pow(Math.max(0, v), 1 / 2.4) - 0.055; return Math.round(Math.min(1, Math.max(0, v)) * 255).toString(16).padStart(2, "0"); }).join("");
      };
      const big = fields.filter((f) => f.share >= 0.005);
      const strong = big.slice(1).sort((p, q) => q.C - p.C)[0];   // the strongest colour other than the ground
      resolve({
        span: +(pct(0.95) - pct(0.05)).toFixed(3), mid: +(mid / N).toFixed(3), meanC: +(sumC / N).toFixed(4),
        white: +(white / N).toFixed(3), black: +(black / N).toFixed(3),
        fields: fields.slice(0, 8).map((f) => ({ share: +f.share.toFixed(3), L: +f.L.toFixed(3), C: +f.C.toFixed(3), h: Math.round(f.h), hex: toHex(f) })),
        over2: fields.filter((f) => f.share >= 0.02).length,
        strong: strong ? { share: +strong.share.toFixed(3), C: +strong.C.toFixed(3), hex: toHex(strong) } : null,
      });
    };
    img.src = dataUrl;
  });
}

function judge(m) {
  const f = m.fields, out = [];
  const t = (ok, text) => out.push((ok ? "  ✓ " : "  ✗ ") + text);
  t(m.span >= 0.36, "light-to-dark span (5th to 95th percentile) " + m.span + " (0.36 or more)");
  t(f[1] && Math.abs(f[0].L - f[1].L) >= 0.3, "two largest fields differ in lightness by " + (f[1] ? Math.abs(f[0].L - f[1].L).toFixed(2) : "n/a") + " (0.3 or more)");
  t(f[0].share >= 0.35 && f[0].share <= 0.75, "largest field " + Math.round(f[0].share * 100) + "% (35 to 75)");
  t(f[1] && f[1].share >= 0.12 && f[1].share <= 0.37, "second field " + (f[1] ? Math.round(f[1].share * 100) : 0) + "% (12 to 37)");
  t(m.over2 >= 4, m.over2 + " fields of 2% or more (4 or more)");
  t(m.mid >= 0.2, "middle tones (L 0.45 to 0.72) cover " + Math.round(m.mid * 100) + "% (20% or more)");
  t(m.meanC >= 0.04 && m.meanC <= 0.08, "mean chroma " + m.meanC + " (0.04 to 0.08; the plates' median is 0.065)");
  t(m.white <= 0.05 && m.black <= 0.05, "pure white " + Math.round(m.white * 100) + "%, pure black " + Math.round(m.black * 100) + "% (5% or less each)");
  if (m.strong) t(m.strong.share <= 0.15, "strongest colour " + m.strong.hex + " (chroma " + m.strong.C + ") covers " + (m.strong.share * 100).toFixed(1) + "% (a field of about a tenth at most)");
  const g = f[0];
  const warm = g.C < 0.02 ? "neutral" : (g.h < 110 || g.h > 330) ? "warm" : "cool";
  out.push("  · the ground " + g.hex + " is " + warm + " (plates: warm field, cool partner in 106 of 120)");
  // the AI default: a cream near #F4F1EA (OKLab about L .957 a .0005 b .009) as the largest field
  if (Math.hypot(g.L - 0.957, (g.C) - 0.009) < 0.025 && warm !== "cool") out.push("  ! the ground is near the AI default cream #F4F1EA: change at least one axis on purpose and write down why");
  return out;
}

(async () => {
  const a = args(process.argv.slice(2));
  const b = await launch();
  const blank = await (await b.newContext()).newPage();
  const shots = [];
  if (a.image) {
    for (const file of a.image) { const ext = file.split(".").pop().toLowerCase(); shots.push([file, "data:image/" + (ext === "jpg" ? "jpeg" : ext) + ";base64," + fs.readFileSync(file).toString("base64")]); }
  } else {
    const url = a._[0];
    if (!url) { console.log("usage: node tools/colour-check.cjs <address> | --image <file>"); process.exit(2); }
    for (const [label, opts] of Object.entries(WIDTHS)) {
      const ctx = await b.newContext(Object.assign({ reducedMotion: "reduce" }, opts));
      const r = await open(ctx, withParam(url, "frame", "1"), { wait: 1200 });
      shots.push([label, "data:image/png;base64," + (await r.p.screenshot()).toString("base64")]);
      await ctx.close();
    }
  }
  for (const [label, data] of shots) {
    const m = await blank.evaluate(measureInPage, data);
    console.log(label + ":");
    console.log("  fields: " + m.fields.slice(0, 6).map((f) => f.hex + " " + Math.round(f.share * 100) + "%").join(", "));
    judge(m).forEach((l) => console.log(l));
    if (a.json) console.log(JSON.stringify(m));
  }
  await b.close();
})();
