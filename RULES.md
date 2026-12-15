# The rules, each with a test

Generalised from the 68 rules of the lectures site's deeper pass (10 December 2026) and the Whole Village lab, with the
decisions Mendel made after them. **Script** means a headless browser can check it (most have a tool in `tools/`);
**eye** means a person must look, at real size, on the real device. "Rests on" names the evidence; the full notes are in
`research/`.

Use them as a checklist when proposing options, and as the measure every option is judged by on its lab page. A project may
turn a rule off; say so in its lab notes with the reason.

## A. First screen

| Rule | Test | Rests on |
|---|---|---|
| Know who the first screen is for. If there are two audiences (a funder and a peer, a newcomer and a regular), one page with two depths, the mode in the address and remembered | Open `?mode=…` in a new tab: same mode | Oculi Mundi, Mouthful of Dust; his "show me both versions" |
| Lead with the real thing working, not a tool: the content doing what only this project does | Eye: no screenshot of controls is the first thing seen | Fortunoff, Letterform |
| One claim that opens its proof in one press, and comes back | Press, Back: same screen, same pixel | NotebookLM; Bederson and Boltman |
| Scale in one plain sentence, each count paired with a thing someone did | Eye: no dashboard tiles | Letterform |
| At most one welcome card, under about 60 words, one button and Skip, once per browser | Second visit shows no card | Pentagram Archive |
| Nothing pops up over the first screen | Script: no element above the main content on load | Sefaria's stacked pop-ups |
| The whole shown already partly unfolded, each part at its stage | Eye: cover any one part, the whole still points to its place | Alexander, Book 2, pp. 252 to 255 |
| Show the whole first and keep it reachable as one object (the overview is the menu) | Eye | Dropbox brand site; Whole Village seed |

## B. Moving between layers

| Rule | Test | Rests on |
|---|---|---|
| The deeper thing opens beside or over what you came from; what you came from does not move | Script: the anchor's top changes by 0 px when it opens (`tools/still-check.mjs`) | Sefaria, Ink & Switch, all six watched winners |
| Never throw a note or source to the bottom of a page | No anchor jump of more than one screen | Public Domain Review's 20,000 px loss |
| Every layer state has an address; Back undoes exactly one step | Script: n clicks in, n Backs out, identical screenshots (`tools/back-check.mjs`) | Sefaria `?with=`, Baymard |
| Back restores scroll to within 10 px at computer and phone width | Script (`tools/back-check.mjs`) | Rijksmuseum's 935 px phone failure |
| Back to a list shows the same item under the pointer, same filters and view | Script | Baymard: 13% of sites fail and people stop opening items |
| One overlay at a time; each has a visible ×; Back closes it | Nothing can open on top of an overlay | NN/g |
| One instrument stays fixed across layers (a player, a step bar, a band) | Same position before and after | Ottografie, Rijksmuseum's search bar |
| Every item lists where else it lives, with a preview on hover | Hover shows it without navigating | Are.na |
| A way up at the top left of every deeper layer plus a trail of the things themselves | Eye | Linear, Rijksmuseum; Whole Village trail |
| What lies deeper is visible too, and the depth order never moves whichever layer you are on | Eye: layer 3 reads as deeper than layer 1 | Whole Village rail, 2026-12-14 |
| One set of layers by default; more on request | Eye | Mendel, 2026-12-14 |
| One mark, one errand: a control that goes home does not also open an overview | Each control has one effect | Mendel, 2026-12-14 |
| Keep the large centres still: menu, frame and main column change least | Screenshot diff: only the inner region changes | Alexander, Book 2, pp. 22, 45 to 48 |
| No frame where the old has gone and the new has not come; a skeleton where the layer will sit | Frame capture: no blank frame | Alexander, Book 2, p. 27 |
| Press feedback within 100 ms | Frame capture | Ink & Switch latency |
| Motion only for the same object carried over, 300 to 400 ms deeper, decelerating, reversed on Back; no whole-page fade | Root fade off; one named element moves | Linear; Material container transform |
| Steps of one item slide 20 to 30 px along one axis in about 250 ms; unrelated sections fade in 150 to 250 ms | Direction reverses on Back | Material shared axis |
| Nothing done many times a session animates (play, seek, filter, next) | Response under 100 ms | Kowalski, Freiberg |
| Nothing past 500 ms; interruptible; off under reduced motion | Script: reduced-motion run shows no movement (`tools/sweep.mjs`) | NN/g |
| Large first, small last, and back the same way (usually, not always: a small thing pressed may lead) | Eye | Alexander, Book 2, p. 218 |
| Interaction is off where nothing happens (no zoom on a map that is only a backdrop) | Script: wheel and pinch do nothing there | Mendel, 2026-12-14 |

## C. Working together (two people, rarely online together)

| Rule | Test | Rests on |
|---|---|---|
| "Since you were here" per person, opening to what changed | Change as one person; the other sees it named and dated | Tam and Greenberg |
| New since your last visit is marked on the thing itself | Mark only on changed items | Feedthrough |
| Three states for anything written: mine, offered (with a title), shared; taken or left whole | No machine merge of text | Upwelling |
| Merge by item, never by whole document; on a conflict keep both and ask once | Two edits to two items both survive | Figma; Hypothesis |
| Store each anchor more than one way (position, time or paragraph, and a short quote); show what cannot be re-found under "moved" | Re-cut the content; nothing vanishes | Hypothesis |
| A titled history, a minibar of where changes fall, replay of how it grew | Eye | Patchwork |
| Following is a read-only view of the other's last save, opt-in; no live cursors | Eye | Figma; Upwelling |
| Comments point at their thing with a line, across pages and layers if need be | The line reaches its target from another layer | Mendel, 2026-12-14 |
| No ceremony: a new item appears at once with no name or type question | One press makes it | Capstone, Muse; his "a project needs no name" |
| Keep search, lists and indexes; never make a canvas the only way to find something | Every item reachable without the canvas | Metamuse |
| Machine-made items keep a distinct look from people's | Eye | Inkbase |
| Author colours only where work is joint | Eye | His choice, lectures site |

## D. Still pages (Alexander, Book 1)

| Rule | Test | Rests on |
|---|---|---|
| Fix positive space, contrast and not-separateness first | Colour every empty region: each compact (1:1 to 1:2) and convex; zones differ in lightness; something crosses each edge | Book 1, p. 238 |
| Levels of scale in steps of about 2 to 3 (up to 5), none over 10, no runs of near-equal sizes | Script: measure window, column, panel, heading, line, letter (`tools/still-check.mjs`) | Book 1, pp. 147 to 149 |
| A boundary made of real units (sources, times, notes), a third to a quarter of the column, not empty gutter | Measure | Book 1, pp. 159 to 162; the daf |
| A shared address on every layer (paragraph numbers, minutes) | Every layer cites the same address | The daf; Nelson |
| One quiet field at the heart of the main centre, detail at its edges | Largest empty region at the focus | Book 1, pp. 222 to 225 |
| Roughness only from content: no ellipsis to keep a grid, no fake grain | Search the CSS for truncation and noise | Book 1, pp. 210 to 217 |
| One family of proportions, radii and angles | List radii and ratios: a few related values | Book 1, pp. 218 to 221 |
| Reading column 34 to 41 em; body 17 to 20 px at 1.5 to 1.65; heading steps 1.25 to 1.4; one serif to read, one sans for controls | Script: computed styles (`tools/still-check.mjs`) | Linear, PDR, Stripe Press, iA |
| Every AI-made thing opens its proof in one press | Click each kind | NotebookLM |
| Check against the AI defaults: a ground near #F4F1EA with a serif display and a warm accent, or a hairline broadsheet, means change one axis on purpose and write down why | Compare tokens (`tools/colour-check.mjs` flags it) | The three clichés |
| Chrome is ink and paper only, so colour always names a place; no emoji in controls; line icons | Eye | Whole Village, 2026-12-11 |
| Choose by the slow comparison: real size, real content, back and forth, a glance and a long look, first inclination recorded apart | Record both choices | Book 1, pp. 316 to 365 |
| WCAG 2.2 AA, keyboard use, captions | Automated check plus keyboard walk | Awwwards scores |

## E. Colour (Alexander, Books 3 and 4, and 120 measured plates)

Tested on a computer screenshot (1440 by 900) and a phone one (412 wide) with `tools/colour-check.mjs`.

| Rule | Test | Rests on |
|---|---|---|
| Light and dark first; good in greyscale | Lightness 5th to 95th percentile spans 0.36 or more; two largest fields differ by L 0.3 or more | Book 4, pp. 186 to 192; 9 in 10 plates |
| A hierarchy of areas: largest 35 to 75%, second 12 to 37%, each further step about half, four or more areas of 2% or more | Cluster the screenshot | Book 4, pp. 174 to 178; 120 plates |
| Middle tones get real area through a frame, rail, band or bar | 20% or more of the screen between L 0.45 and 0.72 | Plates' median 46% |
| Read on a sheet, frame with a ground: body text only on L 0.80 or above (or 0.30 or below) | Each paragraph's surface lightness | Contrast limit |
| No pure white or black in large areas; the sheet below L 0.97 with a trace of hue | No #FFF or #000 field over 5% | Book 3, p. 622 |
| Whole-screen mean chroma 0.04 to 0.08 | Area-weighted mean | Plates' median 0.065 |
| One strong colour as a field of about a tenth at chroma about 0.13; its brightest point under 2%, on what matters now | Strongest colour's share and place | Plates |
| Strong colours are fills, rules and marks, not body text | No body text in the accent | Plates |
| Every neutral leans toward the main hue (within about 25°); section colours share lightness, chroma and undertone | Hue of each near-neutral | Book 4, pp. 206 to 210 |
| A boundary between two fields is a third colour, usually lighter or brighter than both | Sample across each boundary | Book 4, pp. 201 to 206 |
| Carry each main colour into the other field in small amounts | Small marks of A in B and of B in A | Book 4, pp. 192 to 195 |
| No flat large fields: variation from real material, never a repeating CSS weave | Largest area splits into two or more clusters; no periodic pattern | Book 4, pp. 210 to 215 |
| Warm field with a cool partner by default | Hue of ground and strongest colour | 106 of 120 plates |
| Equal fields in many colours is the arrangement he warns against | No more than four kinds of colour in large amounts | Book 4, p. 176 |
| Judge a palette in place, on real pages, phone by day and laptop by night, never as swatches; then write it down once as tokens | Eye; one token file | Book 3, pp. 616 to 622 |
