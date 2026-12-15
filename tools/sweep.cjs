// Load every lab page six ways and report anything wrong: computer and phone width, reduced motion at both, the browser's
// page transitions taken away, and greyscale. "Wrong" = a script error, an answer other than 200, anything wider than the
// screen, or a request to another site.
//
//   node tools/sweep.cjs http://127.0.0.1:8000/lab/ index.html example.html ...
//   --allow fonts.gstatic.com   (a host the pages may call)
const { WIDTHS, launch, args, open } = require("./lib.cjs");

(async () => {
  const a = args(process.argv.slice(2));
  const [base, ...pages] = a._;
  if (!base) { console.log("usage: node tools/sweep.cjs <base address> <page> [page ...] [--allow host]"); process.exit(2); }
  const list = pages.length ? pages : [""];
  const runs = [
    ["computer", WIDTHS.computer],
    ["phone", WIDTHS.phone],
    ["computer, reduced motion", Object.assign({ reducedMotion: "reduce" }, WIDTHS.computer)],
    ["phone, reduced motion", Object.assign({ reducedMotion: "reduce" }, WIDTHS.phone)],
    ["no page transitions", WIDTHS.computer, (p) => p.addInitScript(() => { delete Document.prototype.startViewTransition; })],
    ["greyscale", WIDTHS.computer, null, "grey=1"],
  ];
  const b = await launch();
  const bad = [];
  for (const [label, opts, prep, extra] of runs) {
    const ctx = await b.newContext(opts);
    if (prep) await ctx.addInitScript(() => { delete Document.prototype.startViewTransition; });
    for (const pg of list) {
      let url = new URL(pg, base).href;
      if (extra) { const x = new URL(url); const [k, v] = extra.split("="); x.searchParams.set(k, v); url = x.href; }
      const r = await open(ctx, url, { allow: a.allow });
      const over = await r.p.evaluate(() => document.documentElement.scrollWidth - innerWidth).catch(() => "n/a");
      const problems = [];
      if (r.status !== 200) problems.push("answer " + r.status);
      if (r.errs.length) problems.push(r.errs.join(" | ").slice(0, 300));
      if (over > 0) problems.push("wider than the screen by " + over + " px");
      if (r.ext.length) problems.push("calls another site: " + r.ext[0]);
      if (problems.length) bad.push(label.padEnd(26) + (pg || "(index)") + ": " + problems.join("; "));
      await r.p.close();
    }
    await ctx.close();
    console.log("checked", label.padEnd(26), list.length, "page(s)");
  }
  await b.close();
  console.log(bad.length ? "\nPROBLEMS (" + bad.length + "):\n" + bad.join("\n") : "\nevery page passed every run");
  process.exit(bad.length ? 1 : 0);
})();
