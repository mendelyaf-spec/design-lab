// Shared parts of the lab's checking tools. Needs Playwright (npm i -D playwright; npx playwright install chromium).
// Every tool takes full addresses (http://127.0.0.1:8000/lab/...), so it works on any project served any way.
const { chromium } = require("playwright");

const WIDTHS = {
  computer: { viewport: { width: 1440, height: 900 } },
  phone: { viewport: { width: 412, height: 915 }, isMobile: true, hasTouch: true, deviceScaleFactor: 1 },
};

async function launch() {
  const opts = {};
  if (process.env.LAB_CHROMIUM) opts.executablePath = process.env.LAB_CHROMIUM;
  return chromium.launch(opts);
}

function args(argv) {
  const out = { _: [] };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a.startsWith("--")) { const k = a.slice(2); const v = argv[i + 1] && !argv[i + 1].startsWith("--") ? argv[++i] : true; (out[k] = out[k] || []).push(v); }
    else out._.push(a);
  }
  return out;
}

// Open a page and collect what went wrong: script errors, console errors, requests to other sites.
async function open(ctx, url, o) {
  o = o || {};
  const p = await ctx.newPage();
  const errs = [], ext = [];
  const host = new URL(url).host;
  p.on("pageerror", (e) => errs.push("script error: " + e.message));
  p.on("console", (m) => { if (m.type() === "error" && !/Failed to load resource/.test(m.text())) errs.push("console: " + m.text()); });
  p.on("request", (r) => { const u = r.url(); if (/^(data|blob|about):/.test(u)) return; try { if (new URL(u).host !== host && !(o.allow || []).some((x) => u.includes(x))) ext.push(u); } catch (e) {} });
  const resp = await p.goto(url, { waitUntil: "load" }).catch((e) => { errs.push("could not open: " + e.message); return null; });
  await p.waitForTimeout(o.wait || 900);
  return { p, errs, ext, status: resp ? resp.status() : 0 };
}

module.exports = { WIDTHS, launch, args, open };
