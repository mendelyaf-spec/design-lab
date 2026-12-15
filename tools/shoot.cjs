// Pictures of pages at computer and phone width, for "today" beside the proposals and for looking before he looks.
//   node tools/shoot.cjs <out folder> <address> [address ...]     (adds ?frame=1 so the lab strip is left out)
const fs = require("fs"), path = require("path");
const { WIDTHS, launch, args, open } = require("./lib.cjs");
const withParam = (u, k, v) => { const x = new URL(u); x.searchParams.set(k, v); return x.href; };
(async () => {
  const a = args(process.argv.slice(2));
  const [out, ...urls] = a._;
  if (!out || !urls.length) { console.log("usage: node tools/shoot.cjs <out folder> <address> [address ...]"); process.exit(2); }
  fs.mkdirSync(out, { recursive: true });
  const b = await launch();
  for (const [label, opts] of Object.entries(WIDTHS)) {
    const ctx = await b.newContext(Object.assign({ reducedMotion: "reduce" }, opts, { deviceScaleFactor: 2 }));
    for (const u of urls) {
      const r = await open(ctx, withParam(u, "frame", "1"), { wait: 1200 });
      const name = (new URL(u).pathname.replace(/\/$/, "/index").split("/").pop().replace(/\.html$/, "") || "index") + new URL(u).search.replace(/[^a-z0-9]+/gi, "-");
      const f = path.join(out, name + "-" + label + ".png");
      await r.p.screenshot({ path: f });
      console.log(f + (r.errs.length ? "  (errors: " + r.errs.join(" | ") + ")" : ""));
      await r.p.close();
    }
    await ctx.close();
  }
  await b.close();
})();
