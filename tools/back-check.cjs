// The way back, checked (RULES.md B). Opens a page, scrolls, presses the given things one after another, then presses Back
// as many times, at computer and phone width. Reports:
//   - whether each press gave the page a new address (every state has an address),
//   - how far the watched element moved when each press opened something (what you came from does not move: 0 px),
//   - where Back landed: the scroll must come back within 10 px and the screen must look the same as before.
//
//   node tools/back-check.cjs http://127.0.0.1:8000/lab/example.html --click ".ex-q" --watch "#p2" --scroll 300
//   (--click may be given several times, in order; --watch is optional)
const crypto = require("crypto");
const { WIDTHS, launch, args, open } = require("./lib.cjs");

(async () => {
  const a = args(process.argv.slice(2));
  const url = a._[0], clicks = (a.click || []).filter((x) => x !== true), watch = a.watch && a.watch[0], y0 = +(a.scroll && a.scroll[0]) || 0;
  if (!url || !clicks.length) { console.log('usage: node tools/back-check.cjs <address> --click "<selector>" [--click …] [--watch "<selector>"] [--scroll px]'); process.exit(2); }
  const b = await launch();
  let fails = 0;
  for (const [label, opts] of Object.entries(WIDTHS)) {
    const ctx = await b.newContext(Object.assign({ reducedMotion: "reduce" }, opts));
    const r = await open(ctx, url);
    const p = r.p;
    await p.evaluate((y) => scrollTo(0, y), y0); await p.waitForTimeout(300);
    const start = { y: await p.evaluate(() => scrollY), shot: crypto.createHash("sha1").update(await p.screenshot()).digest("hex"), url: p.url() };
    const lines = [];
    let addr = start.url;
    for (const sel of clicks) {
      const before = watch ? await p.evaluate((s) => { const e = document.querySelector(s); return e ? e.getBoundingClientRect().top : null; }, watch) : null;
      const el = p.locator(sel).first();
      await el.scrollIntoViewIfNeeded().catch(() => {});
      const beforeAfterScroll = watch ? await p.evaluate((s) => { const e = document.querySelector(s); return e ? e.getBoundingClientRect().top : null; }, watch) : null;
      await el.click().catch((e) => lines.push("  could not press " + sel + ": " + e.message.split("\n")[0]));
      await p.waitForTimeout(600);
      const now = p.url();
      const moved = watch && beforeAfterScroll != null ? Math.round((await p.evaluate((s) => { const e = document.querySelector(s); return e ? e.getBoundingClientRect().top : null; }, watch)) - beforeAfterScroll) : null;
      const newAddr = now !== addr; addr = now;
      if (!newAddr) fails++;
      if (moved) fails++;
      lines.push("  press " + sel + ": " + (newAddr ? "new address ✓" : "NO new address ✗") + (moved == null ? "" : ", watched element moved " + moved + " px " + (moved ? "✗" : "✓")));
    }
    for (let i = 0; i < clicks.length; i++) { await p.goBack().catch(() => {}); await p.waitForTimeout(500); }
    const end = { y: await p.evaluate(() => scrollY), shot: crypto.createHash("sha1").update(await p.screenshot()).digest("hex"), url: p.url() };
    const dy = Math.abs(end.y - start.y), same = end.shot === start.shot, sameUrl = end.url === start.url;
    if (dy > 10 || !same || !sameUrl) fails++;
    console.log(label + ":");
    lines.forEach((l) => console.log(l));
    console.log("  after " + clicks.length + " Back: scroll off by " + dy + " px " + (dy > 10 ? "✗" : "✓") + ", screen " + (same ? "identical ✓" : "DIFFERENT ✗") + ", address " + (sameUrl ? "same ✓" : "different ✗ (" + end.url + ")"));
    if (r.errs.length) { fails++; console.log("  errors: " + r.errs.join(" | ")); }
    await ctx.close();
  }
  await b.close();
  console.log(fails ? "\n" + fails + " problem(s)" : "\nthe way back holds at both widths");
  process.exit(fails ? 1 : 0);
})();
