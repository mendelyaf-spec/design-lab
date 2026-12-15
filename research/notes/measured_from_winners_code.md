# Measured numbers behind award-winning and model websites (browser measurement, 10 Dec 2026)

Method (all values below marked "measured" come from this): Playwright/Chromium via the workspace proxy, 1440x900 and 412x915, each site's home page plus one inner content page, after load plus about 2.5 s. Computed styles read with getComputedStyle; every element's computed transition and animation duration and timing function counted (so counts are "elements on that page", including hidden ones); style sheets the page loaded were fetched and searched by regex (cubic-bezier, transition and animation durations, @view-transition, view-transition-name, prefers-reduced-motion, clamp(), max-width); document.getAnimations() read right after hovering the first nav link and the first content link; colour share = median-cut quantisation to 12 colours of the first-screen screenshot (1440x900), so near-identical shades split into several entries (add them) and photographic pages (Rijksmuseum) are not a trustworthy ground measure.
Scripts: /tmp/claude-0/s/649138669794/scratchpad/web/measure.js, quant.py, summ.py. One JSON per site: .../web/measured/<slug>.json; combined array: .../web/measured/all.json (each page record has `shots.first` and `shots.full`). Screenshots: .../web/shots/<slug>-<label>-<desk|phone>-<first|full>.png.
Not read: JavaScript-set durations (GSAP, Framer, Taxi, Barba options), so "motion" below is CSS only plus what getAnimations showed. Scroll-linked and click-opened item animations were not recorded (hover only). A cookie banner was refused only where the record says `cookie: refused` (PDR home, Pentagram work); the Rijksmuseum first-screen shot of the first run had its banner open, and the reruns' palette may still include it.
Refused / unreachable: awwwards.com (502 for the starter script; left alone, awards confirmed through search and award sites instead). No other site refused. Not attempted: Vercel, Teenage Engineering, Dropbox brand site, Obys, Locomotive and the 3D-spectacle studios (time budget; the brief asked for content-heavy sites).

## 1. Which sites, and which award is actually confirmed

### Takeaway
Only two of the eleven have an award I confirmed by an award body's own page; the rest are "well-regarded model sites", and I say so rather than claiming a prize.

### Cited Findings
- Rijksmuseum Collection Online (Fabrique): Gold, European Design Awards 2025, listed with the collection URL — [European Design Awards entry](https://awards.europeandesign.org/winner/261930). Search also lists a Dutch design awards gallery entry for the Rijksmuseum website — [Dutch Design Awards](https://www.dutchdesignawards.nl/en/gallery/rijksmuseum-website/) (title only, page not read).
- Pentagram: the confirmed prize is for a different product, "Pentagram Archive" (AREA 17 and Pentagram), Webby Winner 2026, Best User Experience — [Webby page](https://winners.webbyawards.com/2026/websites-and-mobile-sites/features-design/best-user-experience/363516/pentagram-archive). I measured pentagram.com's home and /work, not the archive site, so the award is for a neighbouring work, not for what I measured.
- The Pudding: search returned several Online Journalism Awards entries for it (journalism awards, not web-design awards) — [ONA entries](https://awards.journalists.org/organizations/the-pudding/). Title level only.
- Cleveland Museum of Art: search surfaced a "Best of the Web" 2014 win for the museum's earlier site — [club-innovation-culture.fr](https://www.club-innovation-culture.fr/cleveland-museum-of-art-grand-gagnant-des-best-of-the-web-awards-2014/) (title only; a 2014 site, not the current one).
- Stripe Press: Awwwards lists inspiration/gallery pages for it — [Awwwards gallery page](https://www.awwwards.com/inspiration/stripe-press-ideas-for-progress-3); a gallery listing is not a site-of-the-day award. Not confirmed.
- Linear, Are.na, iA, Public Domain Review, Letterform Archive: no award found in my searches (a Letterform search returned TDC and European Design entries for other projects, e.g. Primarium by TypeTogether, not for Letterform). They are included as editorial/product models, flagged "award not confirmed".
- Ink & Switch: not an award entry; included because the client named it as a model.

### Inferences
- A finding that holds across confirmed and unconfirmed sites is better evidence than either group alone, but the sample is small (11 sites, 2 pages each).

### Gaps
- Awwwards, FWA and CSS Design Awards pages were not read (Awwwards refused; the others not tried).

## 2. Per-site measurements (desktop 1440; "p" = longest visible paragraph; widths in px)

| Site (page type) | Ground / text (measured) | Body | Heading sizes | Text column | Typefaces |
|---|---|---|---|---|---|
| Rijksmuseum Collection Online (collection; object) | collection page dark photographic; object page body bg rgb(64,71,79), text white, secondary text rgb(194,204,206); home body bg rgb(239,234,231) text rgb(44,41,38) | 18.4 / lh 25.4 | collection h1 137.7 (lh 123.9, bold caps); object h1 23.3 / lh 29.7 bold; h2 18.4 bold, letter-spacing .24 | object p 873 wide at 23.3 px = 37.5 em | one: RijksText (custom) |
| Linear (home; method/introduction) | inner: ground #08090a ~90% of first screen, text rgb(247,248,248), body paragraph rgb(208,214,224) | 16 / 24; article p 17 / 27.2 | home h1 44/44 (-0.44 ls), h2 32/40, h3 24/32; inner h1 72/72 Tiempos Headline serif, -1.58 ls; h2 24/31.9 | 688 wide at 17 = 40.5 em; root `--prose-max-width` 624, `--page-max-width` 1024, homepage max 1344 + 2x16 | Inter Variable, Tiempos Headline (inner h1), Berkeley Mono |
| Ink & Switch (home; essay local-first) | essay ground #fcfcfc 88%, text #000; home first screen #000 94% (dark hero); link `--link-color` #f7505e | 16 / 24 | essay h1 32/40 weight 300 sans; h2 24/32; h3 20/28; home h1 32/48 serif weight 300 | essay p 864 wide at 16 = 54 em (page container 896 incl. 200px aside) | Merriweather (text), Merriweather Sans (headings, nav), Geogrotesque, Fira Mono |
| Public Domain Review (home; essay) | ground #fff + #f2f5f5; text rgb(29,39,49) | 16 / 18.4 (UI); essay p 19.63 / 32.4 | essay h1 37.75/43.4 bold | 665 wide at 19.63 = 33.9 em | Alegreya, Open Sans |
| The Pudding (home; story) | home white 66%; text rgb(38,38,38); accents #951f1f, #4445ed, #93c46a, purple #a239ca token | 16 / 22.4; story p 32 / 48 (wide scrolly layout) | home h3 32/32 -0.8 ls; story h1 144, h2 115, h3 64 | story p 800 wide at 32 = 25 em; home container 1280 | Gooper SemiCondensed, Atlas Grotesk, Atlas Typewriter |
| Stripe Press (home; book page) | home bg rgb(226,233,240); book page blue rgb(20,49,153) 25% with pale text rgb(222,230,255) | 16 / 24 | h2 52.6 / 57.9, -1.58 ls (serif Cardinal Fruit) | book p 528 wide at 16 = 33 em | Cardinal Fruit, Ivar Headline, Suisse, Suisse Mono |
| Letterform Archive (home; about) | white 39% + accent hues; about page black 49% | 18 / 22 (about p 18 / 24.3, +0.36 ls) | home h1 77.8/76.2 weight 300 condensed; about h1 48/50 weight 900 | about p 744 wide at 18 = 41 em | Duplicate Ionic/Sans/Sans XCond family |
| Pentagram (home; work) | first screen orange #ff6c48 36% + dark red #560606 19%; text rgb(26,26,26); secondary rgb(118,118,118) | 19 / 25 | h1 19/25 (headings are body size, weight 500), h2/h3 16/20 | n/a (grid page); `--container-width` 1792, 12 columns, gutters 16 inner / 32 outer | one: Plain |
| Cleveland Museum of Art (collection search; inner page 404) | white 47% + #f5f5f5; text #111 | 13.1 / 19.7 (UI) | h1 62.3/68.6 weight 500 -1.25 ls; h2 44.3/57.6; h3 19.7/26.2 | home container 1440; inner page not measured (404 on my guessed address) | Roboto Serif, Fold Grotesque |
| Are.na (home; about) | white 94%; text #333; token greys #FFF to #000, red #B93D3D, green #238020 | 16 / 16 (UI 14.4 / 20.9); about p 16 / 23.2 | h1/h2 19.2/27.8 | about p 648 wide at 16 = 40.5 em | one: "areal" |
| iA (home; Writer page) | #f9f9f9 49% + whites; text rgb(26,26,26); night section text white | 22 / 36.3 (home); writer p 20 / 30 serif | h1 57/57-60, -0.855 ls; h2 43; h3 28.5 or 20 | writer page container 1024 | iA Sans (Day/Night), iA Serif, iA Writer Mono |

First-screen colour shares (measured, 12-colour median cut; "ground" = largest neutral, accents = saturated entries): Linear inner #08090a 90.1% with #f7f8f8 1.0%, #d8dce2 1.0%, #878b90 1.0% (almost no chroma at all); Ink & Switch essay #fcfcfc 88.4%, #000 5.3%; Are.na about #fff 86.3% (home 93.7%); Pudding story #fff 96.1%, #000 1.0%; PDR essay #fff 70.7% + #f2f5f5 18.3% with beige/ochre entries #e2d3c4 2.9%, #cebc85 0.8%; iA home #f9f9f9 49%, #fff 22.8%, #414c4f 10.6% (dark band); Cleveland home #fff 47.3% + #f5f5f5 13.6%; Letterform home #fff 39.2%, black 11.6%, accent #ce0c67 5.4%; Stripe Press book #193699 24.6% (cloth-blue ground with lilac/grey photo areas); Pentagram home #ff6c48 36.5% (ground is an accent colour). Rijksmuseum: photographic, no single ground.

### Takeaway
Text-first sites hold one neutral ground at roughly 85-96% of the first screen with near-black text and at most one accent; the sites that use colour as identity (Pentagram, Stripe Press, Letterform) give a single hue a third to a quarter of the screen and keep text neutral.

### Inferences
- Measured text width, divided by font size, falls at 25 to 54 em for the reading pages (median about 38 em). At an average character width near half an em that is roughly 65 to 110 characters per line (derived, not counted). The two with the narrowest columns (Pudding 25 em, PDR 34 em, Stripe 33 em) are also the most editorial; Ink & Switch's 54 em is the longest and sits beside a 200px aside.
- Heading size ratios between adjacent levels measured: Linear inner 72 to 24 = 3.0, 24 to 17 = 1.41; Linear home 44 to 32 = 1.38, 32 to 24 = 1.33; Ink & Switch 32 to 24 to 20 = 1.33 and 1.2; PDR essay h1 to body 37.75 to 19.63 = 1.92; Stripe h2 to body 52.6 to 16 = 3.3. No site follows one modular ratio throughout; adjacent steps of 1.2 to 1.4 for working headings, with one large jump for the display line, is the recurring shape.
- Typeface count per site: one (Rijksmuseum, Pentagram, Are.na) to three (Ink & Switch, Pudding, Stripe); two where a serif carries reading (PDR, Linear inner, iA).

### Gaps
- Quantisation is of one screenshot at one scroll position per page; shares will differ on other screens.

## 3. Motion (measured from CSS and the live page)

| Site | Most frequent computed transitions (duration / curve; element count) | Curves defined in the sheets (count of occurrences) | Reduced-motion rules (count) | View Transitions | Libraries seen |
|---|---|---|---|---|---|
| Rijksmuseum | 0.2s linear (79); 0.8s+0.4s ease (48); 0.4s ease (33); 0.5s ease (13) | none custom (ease/linear/ease-in-out only) | 138 | none | none global (Micrio viewer variables) |
| Linear | 0.15s cubic-bezier(.25,.46,.45,.94) (111); 0.15s ease (88+16); 0.1s ease (36); 0.16s same curve (27) | cubic-bezier(.32,.72,0,1) (21 uses, durations .4s and .5s in the sheet) | 12 | none (document.startViewTransition exists in the browser but no rules) | Taxi (global) |
| Ink & Switch | no transitions at all | none | 0 | none | none |
| Public Domain Review | 0.3s ease (152 home, 297 essay) | five different in-out curves, 1 to 3 uses each, e.g. (.785,.135,.15,.86) | 4 | none | none |
| The Pudding | 0.25s ease (92 on home); story page 1s on SVG | (.65,0,.35,1), (.55,0,1,.45) | 4 | none | none global (Svelte animation names) |
| Stripe Press | 0.4s ease (124); 0.5s ease-in-out (64+62); 0.9s cubic-bezier(.22,1,.36,1) (64, book page); 0.2s ease (117) | (.22,1,.36,1) | not in CSS I could read | none | Next.js |
| Letterform Archive | 0.2s ease-in-out (226-247, nearly everything) | (.4,0,.6,1), (.28,.84,.42,1) and three others; 8 linear() easings | 10 | none | Swiper |
| Pentagram | 0.3s (.4,0,.2,1) (188); 0.4s same (63); 0.15s same (20); 1s ease (13) | (.59,.01,.28,1) in 26 places, (.4,0,.2,1) in 18, (.25,.46,.45,.94) in 6 | 2 | none | gsap, Barba (page transitions are scripted; durations not read) |
| Cleveland | 0.15s (.4,0,.2,1) (217) | (.4,0,.2,1), (0,0,.2,1) | 3 | none | Next.js |
| Are.na | 0.05s ease (24); 0.15s/0.18s mix; 0.24s (.22,1,.36,1) (11) | (.22,1,.36,1) 20, (.16,1,.3,1) 8, (0,1,1,1) 4 | 52 | none | Next.js |
| iA | 0.2s ease (146 home, 267 writer); 0.35s ease (57) | (.22,1,.36,1), (.37,0,.63,1) | 27 | none | none |

What hover did (getAnimations, 40 ms after pointer entry): Linear nav link: color and stroke-dashoffset transitions 100 ms ease; Pudding: transform 250 ms ease on nav and content links; Pentagram /work nav: opacity and transform 400 ms (.4,0,.2,1); Letterform: outline-width 200 ms ease-in-out. The others returned nothing within that window (their transition either ended or the target was not an animated link).

### Takeaway
No site I measured uses the View Transitions API (zero @view-transition, view-transition-name or ::view-transition rules in 11 sites); page changes, where present, are scripted (Pentagram: Barba + gsap, Linear: Taxi). In CSS, small changes sit at 100 to 300 ms, with 150 to 250 ms the commonest; only Stripe Press, Rijksmuseum and Linear's sheet reach 400 to 900 ms, and those are on large reveals.

### Cited Findings
- Recurring duration values counted from the sheets: .2s and .3s dominate (PDR .3s 238 occurrences, Letterform .2s 235, Rijks .25s 91 and .2s 86 and .5s 76); Linear .4s (17) and .5s (15) for its larger reveals and .1 to .16s for hover.
- Easing families seen: ease-out exponential/quint (.22,1,.36,1) at Are.na, iA, Stripe Press; strong decelerate (.32,.72,0,1) at Linear; the old Material standard curve (.4,0,.2,1) at Pentagram and Cleveland; ease-out-quad (.25,.46,.45,.94) at Linear hover and Pentagram; plain `ease` / `ease-in-out` at Rijksmuseum, PDR, Letterform, iA.
- Reduced motion is handled in the CSS of 10 of 11 sites (Ink & Switch has no motion at all to reduce); Stripe Press's readable sheet was tiny (3 kB) so its absence is uncertain.

### Inferences
- The ease-out exponential curve is the most "designed" choice among well-regarded product and editorial sites (4 of 11), and simple ease is what most of the museum and editorial ones use; neither group makes motion the point.
- Ink & Switch, the client's named model, has no transitions and no animations: its qualities are layout, type and the writing, not motion. That is relevant to the "restraint" end of the brief.

### Gaps
- GSAP, Taxi and Barba timings (the real page-change durations at Pentagram and Linear) were not read; page-change durations are therefore not measured for any site.
- Scroll-triggered reveals, parallax and opened-item animations were not recorded.

## 4. Layout numbers measured

- Linear: `--page-max-width` 1024, `--prose-max-width` 624, homepage max 1344 plus 16 outer padding, `--page-padding-inline` 24, `--header-height` 64, 4 grid columns on the root; layered z-index tokens (dialog 700, tooltip 1100, context menu 1200).
- Pentagram: container 1792, 12 columns, inner gutter 16, outer gutter 32, spacing tokens from .25rem in steps (.5, .75, 1.125, 1.5, 2rem).
- Ink & Switch: `--page-width` 62rem; column `--col` = 3 units and `--gap` 2 units of `min(100vw / 62, 1rem)`; essay page: 896 container with a 12.5rem aside, column gap 2rem.
- Rijksmuseum: navigation height 90 px; max-widths 410, 680, 812 px recur in the sheet.
- Pudding home container 1280; Are.na max-widths 520 and 900; iA 1024 and 44rem; Cleveland 64rem and 120rem.
- On the phone (412 px) all sites except iA's Writer page (scrollWidth 422, a 10 px overflow) fit with no horizontal scroll; body text stays 16 to 18 px on every site and reading paragraphs on phones measured 372 to 387 px wide (the full width less 12 to 20 px margins).

## 5. Comparison with published guidance

### Cited Findings
- Material Design 3 duration tokens: short 50 to 200 ms (examples read: 100, 150, 200), medium 250 to 400 ms, long 450 to 600 ms, extra-long 700 to 1000 ms for ambient motion; emphasized-decelerate CSS curve cubic-bezier(0.05, 0.7, 0.1, 1.0), standard cubic-bezier(0.2, 0.0, 0, 1.0); the page also notes this easing/duration system is "no longer maintained" in favour of springs for the Expressive update — [M3 tokens](https://m3.material.io/styles/motion/easing-and-duration/tokens-specs).
- IBM Carbon: productive motion standard curve cubic-bezier(0.2, 0, 0.38, 0.9) for task-focused moments; expressive standard cubic-bezier(0.4, 0.14, 0.3, 1) kept for occasional important moments such as opening a page — [Carbon motion](https://www.carbondesignsystem.com/building-blocks/foundations/motion/overview). I did not read Carbon's millisecond tokens.
- Nielsen Norman Group: most UI animations 100 to 500 ms; about 100 ms for simple feedback such as a toggle; 200 to 300 ms for substantial screen changes such as a modal; 400 ms is a slow animation for big movements; 500 ms starts to feel like a drag; respect reduce-motion; more frequent animations should be shorter and subtler — [NN/G](https://www.nngroup.com/articles/animation-duration/).
- Not retrieved: Apple HIG motion, Val Head / Rachel Nabors, Vercel Web Interface Guidelines (time budget).

### Inferences
- The measured sites' hover and small-state changes (100 to 250 ms) agree with NN/G's 100 to 300 ms and M3's short tokens. The sites' dominant curves are not Material's: the ease-out exponentials sit close to M3's emphasized-decelerate in shape (fast start, long soft landing), Pentagram and Cleveland use the older Material standard curve.
- No measured site goes past 500 ms on routine interaction except Stripe Press (0.9 s on book-page reveals) and the Pudding's 1 s SVG transitions, both "expressive" moments in Carbon's sense.

## 6. Recommended tokens for a text-heavy archive

These are my recommendations, derived from the measurements and guidance above, not measured values.

- Durations: 120 ms (hover, press, focus; measured sites 100 to 160 ms, NN/G about 100 ms), 200 ms (menus, tooltips, small reveals; Letterform and iA 200 ms, M3 short4), 300 ms (side panel, drawer or Sources panel opening; PDR 300 ms, NN/G 200 to 300 ms), 450 ms only for a layer change that carries the reader to a different place (matches the 400 to 500 ms where Linear's larger reveals and M3 medium4/long1 sit). Nothing routine above 500 ms.
- Curves: one ease-out for everything entering or moving, cubic-bezier(.22,1,.36,1) (used by Are.na, iA, Stripe Press) or Linear's (.32,.72,0,1) if a sharper start is wanted; plain ease for colour and opacity only; no linear except progress.
- Reduced motion: every site that has motion has a `prefers-reduced-motion` rule; do the same, with the layer change becoming a cross-fade of 0 to 120 ms.
- Type: reading column 34 to 41 em wide (measured PDR, Stripe, Linear, Letterform, Rijksmuseum object), i.e. about 620 to 690 px at 17 to 18 px; body 17 to 20 px with line height 1.5 to 1.65 (Linear article 17/27.2 = 1.6; PDR essay 19.63/32.4 = 1.65; iA 20/30 = 1.5); heading steps of about 1.25 to 1.4 with one larger display step; one serif for reading plus one sans for interface (Linear inner, PDR, iA, Ink & Switch) rather than a single face.
- Colour: one neutral ground covering about 85 to 95% of a reading screen, near-black text (#000 to #1d2127 measured), one accent of limited area (Ink & Switch uses #f7505e for links only); a coloured identity ground (Stripe Press blue, Pentagram orange) works only on landing and book/work pages, not on reading pages.
- Page changes: none of the 11 measured sites uses View Transitions yet, so a prototype using them would be ahead of the sample rather than following it; the sites that do change pages smoothly do it with a script library (Barba, Taxi), durations not measured.

## For the two audiences (donor; another rabbi judging it as software)
- Donor: the high-production sites in this sample (Rijksmuseum, Pentagram, Stripe Press) get their effect from large display type (Rijks h1 137.7 px, Stripe h2 52.6 px) and a big colour or image field, not from long animations; measured transitions on them are mostly 200 to 500 ms.
- Rabbi judging software for his recordings: the sites built for sustained reading (Ink & Switch, PDR, Are.na, iA) have almost no motion and a 34 to 54 em text column; Ink & Switch has none at all.
