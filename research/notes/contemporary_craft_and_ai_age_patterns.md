# Contemporary craft, AI-age patterns and the 2026 web platform

Status: complete, 10 December 2026 (a first helper's partial draft, kept and continued). Basis tags: [own] = the
person's or team's own write-up, [docs] = official documentation, [third] = a third party's description, [inference] = mine.

## 1. Craft: what leading designers publish about motion, layering, detail and restraint

### Takeaway
The published numbers agree closely: most interface motion 100 to 300 ms, ease-out for things entering or leaving,
nothing animated for actions repeated hundreds of times a day, never scale from 0, transitions (retargetable) rather than keyframes
for anything a person can interrupt.

### Cited Findings
- Emil Kowalski, frequency rule: actions done 100+ times a day (keyboard shortcuts, command palette toggle) get no animation; tens of
  times a day, remove or sharply reduce; occasional (modals, drawers, toasts) standard animation; rare or first-time may have delight.
  Never animate keyboard-initiated actions. [own, his published agent skill "review-animations" STANDARDS.md, undated, read 2026-12]
  (https://raw.githubusercontent.com/emilkowalski/skills/main/skills/review-animations/STANDARDS.md)
- Emil Kowalski, easing: ease-out for entering and exiting, ease-in-out for things moving or morphing on screen, ease for hover and
  colour, linear only for constant motion; never ease-in on UI. Curves: strong ease-out cubic-bezier(0.23, 1, 0.32, 1); strong
  ease-in-out cubic-bezier(0.77, 0, 0.175, 1); iOS-like drawer cubic-bezier(0.32, 0.72, 0, 1). [own] (same URL)
- Emil Kowalski, durations: button press 100 to 160 ms; tooltips and small popovers 125 to 200 ms; dropdowns 150 to 250 ms; modals and
  drawers 200 to 500 ms; UI stays under 300 ms except modals, drawers, sheets, toasts (Sonner toasts 400 ms ease). After the first
  tooltip, later ones skip delay and animation. [own] (same URL)
- Emil Kowalski, physicality: never animate from scale(0), start at 0.9 to 0.97 with opacity 0; popovers scale from their trigger
  (transform-origin), modals from centre; press feedback scale(0.97) over 160 ms ease-out (range 0.95 to 0.98). Springs: "Apple-style"
  duration 0.5, bounce 0.2; keep bounce 0.1 to 0.3 and mostly avoid it. Stagger 30 to 80 ms apart, never blocking interaction; example
  300 ms ease-out, 8 px translateY. Blur 2 px to mask imperfect crossfades, under 20 px. Reduced motion: keep opacity and colour,
  drop transform movement ("fewer and gentler, not none"). Hover transforms only under (hover: hover) and (pointer: fine). [own] (same URL)
- Emil Kowalski, "Great Animations": natural, fast (ease-out, mostly under 300 ms), purposeful, performant (transform and opacity),
  interruptible, accessible, cohesive; Raycast named as an app with no animation that still feels right; a 500 ms enter is given as an
  example of frustrating delay. [own] (https://emilkowal.ski/ui/great-animations)
- Rauno Freiberg, "Invisible Details of Interaction Design" (July 2023): frequent actions should often be unanimated (command menu
  used hundreds of times a day felt sluggish when animated; macOS context menus appear instantly and only fade out); gestures should
  respond from the first pixel, not after a threshold; lightweight reversible actions may fire mid-gesture, destructive ones on
  release; spatial consistency (things come from and return to where they live); "scroll landmarks" for returning to a place.
  [own] (https://rauno.me/craft/interaction-design)
- Jakub Krehel, "Details that make interfaces feel better": text-wrap balance on titles and pretty on paragraphs; concentric radius
  (outer = inner + padding, e.g. 12 + 8 = 20 px); icon swaps animate opacity, scale and blur together; tabular-nums; transitions for
  interactions, keyframes only for run-once sequences; staged enter with translateY(8px), blur(8px), opacity 0; softer exits than
  enters (exit to -70% with opacity 0 and blur 4 px, spring 0.45 s, bounce 0); layered shadows in place of borders
  (0 0 0 1px rgba(0,0,0,.06), 0 1px 2px -1px rgba(0,0,0,.06), 0 2px 4px rgba(0,0,0,.04)); 1 px image outline at 10% opacity.
  [own, undated] (https://jakub.kr/writing/details-that-make-interfaces-feel-better)
- Linear, "How we redesigned the Linear UI (part II)" (28 March 2024, Karri Saarinen with Yann-Edern Gillet, Andreas Eldh, Romain
  Cascino): goals were less visual noise, strict alignment, more hierarchy and density; colour moved from HSL to LCH and a theme went
  from 98 variables to three (base, accent, contrast); elevation levels (background, panel, dialog, modal) defined in LCH; Inter
  Display for headings only; about six weeks; navigation deliberately not overhauled ("refine, not take apart"). [own]
  (https://linear.app/blog/how-we-redesigned-the-linear-ui)
- Linear, "A Linear spin on Liquid Glass" (21 October 2025, Robb Böhnke): built their own restrained glass (blur base, subtle
  gradient, shader highlight, soft shadow) and skipped refraction because it can make dense interfaces harder to read. [own]
  (https://linear.app/blog/linear-liquid-glass)
- Vercel, Web Interface Guidelines (living document; read 2026-12-10 from the public repo
  https://github.com/vercel-labs/web-interface-guidelines, the source of https://vercel.com/design/guidelines): honour
  prefers-reduced-motion; prefer CSS over the Web Animations API over JS libraries; animate only when it clarifies cause and effect
  or adds deliberate delight; animations cancelable by input; transform-origin where the motion "physically" starts; never
  `transition: all`; URL holds state so Back/Forward and refresh work; scroll position restored on Back/Forward; spinners get a
  150 to 300 ms show-delay and a 300 to 500 ms minimum so fast answers do not flicker; mutations finish under 500 ms; optimistic
  updates with Undo; tabular numbers; scroll-margin-top on linked headings; `overscroll-behavior: contain` in drawers. [own]
- Benji Taylor, "Family Values" (8 July 2024, https://benji.org/family-values): three principles, simplicity, fluidity, delight.
  The "dynamic tray": transient steps appear as trays over the current screen or grow out of the button pressed, so context is
  kept instead of being replaced by a full-screen step; each following tray has a different height so the change is unmistakable;
  the tray's title icon both dismisses the first tray and steps back through the sequence. Tabs switch with a short directional
  slide (tap a tab to the left, content moves left): "We fly instead of teleport." Text morphs between labels by sharing letters.
  Against "redundant animation": an element that stays from one step to the next must stay put, never duplicate itself. [own]
- Apple, "Designing Fluid Interfaces" (WWDC 2018, session 803, transcript at https://developer.apple.com/videos/play/wwdc2018/803/):
  response (people are very sensitive to latency; hunt down every timer and delay), constant redirection and interruption (a
  gesture can change its mind mid-way; this is faster than deciding first), spatial consistency (things leave and return by
  symmetric paths; iOS navigation slides in from the right and Back returns it to the right), hint in the direction of the
  gesture, keep momentum and let content coast to an imperceptible stop. [own] Spring numbers usually quoted from this talk
  (damping ratio about 1 for no bounce, "response" about 0.3 to 0.5 s) come from third-party write-ups such as
  https://medium.com/@nathangitter/building-fluid-interfaces-ios-swift-9732bb934bf5; I did not confirm them in the transcript. [third]
- Apple, "Meet Liquid Glass" (WWDC 2025, session 219, https://developer.apple.com/videos/play/wwdc2025/219/): glass is a functional
  layer for controls and navigation that floats above content; best reserved for the navigation layer; never glass in the content
  layer, never glass on glass, or the hierarchy muddies; a menu "pops open" out of its button so the relation between button and
  content stays clear; scroll edge effects keep separation between UI and content; concentric corners with the window. [own]
  Inference: the lesson for a web archive is not the look of glass but the rule of two layers (content, and one navigation layer
  over it), which matches Linear's restrained glass above.
- Google Material motion (Material Components Android docs, https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md,
  read 2026-12-10): four transition patterns. Container transform for elements that include a container; "creates a visible
  connection between two UI elements" (a list row grows into its detail page). Shared axis (forward and backward) for a spatial or
  navigational relationship, along x, y or z. Fade through (top level) for elements with no strong relationship (bottom-nav
  destinations). Fade for things entering or leaving inside the screen (a dialog). Library defaults about 300 ms for each.
  Durations run 50 ms to 1000 ms in 16 steps; "duration should increase as the area/traversal of an animation increases".
  M3 easing: emphasized decelerate cubic-bezier(0.05, 0.7, 0.1, 1) for entering, emphasized accelerate cubic-bezier(0.3, 0, 0.8,
  0.15) for leaving, standard cubic-bezier(0.2, 0, 0, 1). M3 Expressive spring tokens (damping ratio, stiffness): fast spatial 0.9 /
  1400 (buttons, switches), default spatial 0.9 / 700 (sheets, drawers), slow spatial 0.9 / 300 (full screen); "effects" springs for
  colour and opacity use damping 1 (no overshoot) at 3800 / 1600 / 800. Position may overshoot slightly, colour and opacity never.
  [docs] The m3.material.io pages themselves need JavaScript and could not be read as text.
- IBM Carbon motion (https://carbondesignsystem.com/elements/motion/overview/, read 2026-12-10): two modes. Productive motion
  (efficient, subtle, out of the way: button states, dropdowns, revealing information) and expressive motion (reserved for
  significant moments: opening a new page, the primary action, system alerts). Curves: standard productive cubic-bezier(0.2, 0,
  0.38, 0.9), standard expressive cubic-bezier(0.4, 0.14, 0.3, 1), exit productive cubic-bezier(0.2, 0, 1, 0.9). Durations: fast-01
  70 ms (button, toggle), fast-02 110 ms (fade), moderate-01 150 ms (short movement), moderate-02 240 ms (expansion, toast), slow-01
  400 ms (large expansion), slow-02 700 ms (background dimming). Checklist asks whether micro-interactions sit at 90 to 120 ms. [docs]

### Inferences
- Every system splits motion into two registers: quick and quiet for the work (Carbon productive, Kowalski's under-300 ms, Vercel's
  "only when it clarifies") and slower, rarer motion for the few moments that change place (Carbon expressive, Material's 300 to
  500 ms container transform). For the lectures site: page-to-page layer changes are the expressive moments; play, seek, filter,
  tick a box are productive and should be near-instant. [inference]
- The numbers cluster: 100 to 200 ms for small things, 250 to 400 ms for a change of place, about 500 ms as an upper limit for a
  full-screen move; enter with a decelerating curve, leave faster with an accelerating one; position may overshoot a little,
  opacity and colour never. [inference from the sources above]

### Gaps
- The first helper's WebFetch of vercel.com, benji.org, Carbon, m3.material.io and linear.app/method stalled on a permission
  prompt. In the resumed pass Vercel (via its GitHub source), Family Values, Carbon and Material (via the component docs) were read
  as plain text from the shell. linear.app/method and m3.material.io render only with JavaScript and were not read.

## 2. Which transition suits which relationship

### Takeaway
Pick the motion from the relationship between the two views, not from taste: grow the thing pressed into the place it opens
(deeper), slide along one axis that reverses on Back (siblings and steps), plain quick cross-fade for unrelated places, rise or
scale from the trigger for a layer over the page, and morph in place for a change over time. [inference built on the sources below]

| Relationship (lectures-site example) | What persists | What moves | Duration and easing | Back | Sources |
|---|---|---|---|---|---|
| Parent to child, going deeper (All lectures → a lecture; a quoted source → its text) | The menu, the player bar if playing; the card's title becomes the page title | The pressed card grows into the page (container transform); the rest fades | 300 to 400 ms; decelerate on enter, e.g. cubic-bezier(0.05, 0.7, 0.1, 1) or (0.23, 1, 0.32, 1) | The page shrinks back into the same card at the same scroll place | Material container transform, "visible connection" [docs]; Apple symmetric paths [own]; Vercel scroll restore [own] |
| Siblings, steps of one thing (Listen → Article → Audio → Publish; lecture to next lecture) | Title, step bar, player | Content slides a short distance (about 8 to 30 px, or 20% of width) along x, with fade | 250 to 300 ms ease-out; ease-in-out for things moving on screen | Direction reverses: left step, content moves left | Material shared axis [docs]; Family directional tabs, "fly instead of teleport" [own]; Chrome types forwards/backwards [docs] |
| Unrelated places (Archive ↔ Explore ↔ Workspace tabs, search) | The menu only | Quick fade-through, no shared element | 150 to 250 ms; old out faster than new in | Same fade | Material fade through [docs]; Carbon fast/moderate 110 to 240 ms [docs] |
| A layer laid over the page (source card, Added drawer, canvas dial, popover) | The page under it, dimmed but visible | The layer rises or scales from its trigger (start at scale 0.95 to 0.97, never 0) | 150 to 250 ms for popovers, 200 to 500 ms for drawers, exit faster than enter; drawers cubic-bezier(0.32, 0.72, 0, 1) | Dismiss returns it to the trigger | Kowalski [own]; Family trays [own]; Liquid Glass "pops open" from its button, one navigation layer only [own] |
| A change over time (recording → transcript → article → published; edits in a paragraph) | The words themselves; the paragraph's place on the page | Only what changed: words struck, inserted, recoloured; a status tick | 150 to 300 ms per change; stagger 30 to 80 ms at most | Undo reverses the same motion | Family text morph and "no redundant animation" [own]; Descript strike-through "Ignore" (edits visible, not erased) [docs] |
| Frequent actions (play, seek, filter, next paragraph, keyboard) | Everything | Nothing, or a 100 to 160 ms press response | Near-instant | n/a | Kowalski frequency rule [own]; Rauno command menu [own]; Apple "response" [own]; Carbon 70 to 120 ms [docs] |

Rules that apply to every row:
- Interruptible: a second click or Back mid-transition must take effect at once; use CSS transitions (which retarget) rather than
  keyframes for anything a person can interrupt (Kowalski, Krehel, Vercel, Apple redirection). Cross-document view transitions can
  be skipped by navigating again; the next page wins. [own/docs]
- Direction-aware Back: Back is a `traverse` navigation; read `navigation.activation` in `pagereveal` and add a "back" type so the
  reverse animation plays (Chrome docs). [docs]
- Reduced motion: keep opacity and colour, drop movement and scale (Kowalski); wrap the opt-in in a reduced-motion media query
  (Chrome guide). The site already has one global reduced-motion rule (CLAUDE.md, outside design review). [own/docs]
- Bigger area, longer duration, never past about 500 ms for a whole-screen change (Material duration rule; Kowalski). [docs/own]


## 3. AI-era patterns done well

### Takeaway
The serious AI-era interfaces share one principle: the machine's output is always tied to a source a person can check in one step,
and the AI sits on a workbench of ordinary, predictable interface rather than replacing it with chat. For an archive of spoken
lectures that means: every summary, chapter, index entry or idea opens the exact words in the recording, highlighted, with the
audio ready at that moment.

### Cited Findings
- Source-grounded answers. NotebookLM: "Inline citations now take you directly to supporting passages in your sources" (Google,
  6 June 2024, https://blog.google/technology/ai/notebooklm-goes-global-support-for-websites-slides-fact-check/). [own] What makes
  it trustworthy (inference): the citation is a number on the claim, opening the passage itself, not a link to a whole document.
  Perplexity and Elicit work the same way by repute; I did not read a primary source for them in this pass. [gap]
- The workbench, not the chat. Karri Saarinen, "Design for the AI age" (Linear, 7 April 2025,
  https://linear.app/blog/design-for-the-ai-age): chat is "a very weak and generic form"; artifacts feel like a band-aid; better to
  build a functional application with traditional UI and add AI functions to it, the way tools sit on a carpenter's workbench;
  designers must "build the banks" of the river. [own] This is the design answer to "native to the AI age": the archive is the
  workbench; Claude's work (cleaned text, cuts, sources, ideas) appears as marked, reversible items on it.
- Text at several levels of detail. Amelia Wattenberger, "Fish eyes" (2 December 2024, https://wattenberger.com/thoughts/fish-eye):
  text can be read at several levels of abstraction, from a one-line summary to the full paragraph, and the better interface shows
  several levels at once, like a fish-eye lens, the focused paragraph in full and the surrounding story as layered summaries, rather
  than making the reader switch between them. Her 2023 AI Engineer talk "Climbing the ladder of abstraction" (notes at
  https://gist.github.com/cedrickchee/95ea8d0212a0561388cf882046e98002, a third party's summary) says AI's job is to generate the
  levels and the interface's job is to "glue them together" so moving between them is easy. [own; third for the talk]
- Transcript as the editing surface. Descript (help page, https://help.descript.com/getting-started/edit-like-a-doc): delete a word
  in the transcript and it disappears from the audio; editing is non-destructive (the media is hidden, not destroyed); "Ignore"
  crosses words out but keeps them visible. [docs] The site already follows this on its article page.
- Audio with AI chapters and capture. Snipd (App Store listing, https://apps.apple.com/us/app/id1557206126; Latent Space write-up,
  14 March 2025, https://latent.space/reading/snipd-podcast-learning/): real-time animated transcripts, AI-generated chapters,
  search inside an episode, and a "snip" captured by triple-tapping headphones, saved and summarised. The team expected people to
  consume clips and found they used them to learn and keep knowledge. [own/third] A user review warns that the snip gesture took over
  the 15-second skip back, which people use far more often: a capture feature must never take a frequent action's place. [third]
- Command palettes. Rauno: the command menu is used so often that animating it made it feel slow, so it opens instantly [own,
  section 1]. Raycast is Kowalski's example of a well-liked app with almost no animation [own, section 1].
- Spatial canvases: covered by the first report (Muse, Ink & Switch); tldraw's AI experiments were not reached in this pass. [gap]

### Inferences
- For the donor's screen: the strongest single demonstration is a claim that opens its proof, e.g. an index entry or an idea that,
  when pressed, grows into the lecture paragraph with the words highlighted and the audio cued, then shrinks back. It shows
  production value and usefulness in one gesture and is what NotebookLM made people trust.
- For a rabbi judging it as a service for his own recordings: the Descript and Snipd lessons matter more: the transcript is the
  surface, edits are visible and reversible, chapters and search work inside a recording, and nothing AI-made is presented as his
  words without a way to hear the original.


## 4. Telling serious work from generic AI output

### Cited Findings
- Anthropic's own account (Claude blog, "Improving frontend design through Skills", undated, read 2026-12-10,
  https://claude.com/blog/improving-frontend-design-through-skills): unguided, a model "will almost always" produce Inter, purple
  gradients on white, minimal animation; the cause is "distributional convergence", sampling from the high-probability centre of
  the training data. [own] The same article's suggested escape fonts include Newsreader, Space Grotesk, Bricolage Grotesque,
  Playfair, IBM Plex. [own]
- The second wave. A third party's reading of Anthropic's rewritten frontend-design skill (Ken Imoto, dev.to, 3 July 2026,
  https://dev.to/kenimo49/anthropic-rewrote-frontend-design-skill-3-ai-design-cliches-named-with-hex-codes-22m4) quotes it naming
  three new AI defaults: (1) warm cream ground near #F4F1EA with a high-contrast serif display and a terracotta accent; (2)
  near-black ground with one bright acid-green or vermilion accent; (3) broadsheet layout with hairline rules, zero radius and dense
  newspaper columns. All are "defaults rather than choices". [third; I could not find the primary file locally]
- A design studio's list (925 Studios, 14 June 2026, https://www.925studios.co/blog/ai-slop-design-tells): the cluster that gives it
  away is Inter, an indigo-to-purple gradient, three rounded feature cards with thin-line icons, weightless headline copy, a hero that
  could belong to any product. Any one alone is fine; together they are the tell. [third, a studio selling its services]
- Saarinen, "Output isn't design" (Linear, 17 April 2026, https://linear.app/blog/output-isn-t-design): AI tools generate plausible
  form quickly but do not help understand the problem; products that "look polished ... at first glance" unravel in use; he still
  prefers designing visually to prompting; he grounds this in Christopher Alexander's *Notes on the Synthesis of Form* (design as fit
  between form and context). [own] This matters for Mendel: the most respected product designer on this list reaches for the same
  author he does.
- Linear chose restrained glass and skipped refraction for legibility (section 1); Apple keeps glass to one navigation layer (section
  1). Glass everywhere is a tell; glass for one floating layer is the house style of 2025-26. [own + inference]

### Inferences
- The lectures site's live "Warm paper" ground #F6F4EF with Source Serif is within a hair of cliché (1) (#F4F1EA, serif). The lab's
  first report already sensed this. The lab's "daf" lecture layout with hairline rules risks cliché (3). Neither is wrong for a
  Talmud-shaped archive, but each must look chosen: a palette from the material itself (a real binding, a real daf's paper and ink),
  a specific Hebrew face, a signature element nobody else has (the thread from words to source). [inference]
- The surest sign of serious work is not the look but fit: frequent actions instant, Back exact, every AI claim checkable. A donor
  sees polish; a rabbi tests whether it holds up when used. Saarinen's point is that the second test is the one that counts.


## 5. The web platform in late 2026 for a static multi-page site

### Takeaway
As of this week every engine ships cross-document View Transitions: Chrome and Edge since 126, Safari since 18.2, and Firefox since
162 (released 8 December 2026). So the lectures site can animate its own page loads with CSS alone and no framework; browsers without
it simply change pages as today. Speculation Rules (prerender) are Chrome and Edge only (Safari 27.3 in beta), and are what makes the
transition feel instant.

### Support table
Sources: MDN browser-compat-data 8.1.13 (timestamp 10 Dec 2026, via https://unpkg.com/@mdn/browser-compat-data/data.json; the same
data drives the compatibility tables on https://developer.mozilla.org), cross-checked against caniuse data updated 7 Dec 2026
(https://caniuse.com/cross-document-view-transitions). Current stable releases at that date: Chrome 158 (17 Nov 2026), Safari 27.2
(26 Oct 2026), Firefox 162 (8 Dec 2026). Version = first version with support. [docs]

| Feature | What it gives a layered site | Chrome/Edge | Safari | Firefox |
|---|---|---|---|---|
| `@view-transition { navigation: auto }` (cross-document) | Animate between two pages of the site: the lecture card grows into the lecture page | 126 | 18.2 | 162 (caniuse still marks it partial; BCD is newer) |
| `view-transition-name`, `match-element` | Pair "the same thing" on two pages (title, player bar, step bar) so it morphs instead of fading | 111 / 137 | 18 / 18.4 | 144 |
| `view-transition-class` | One animation rule for many named elements (every card) | 125 | 18.2 | 144 |
| View transition types, `:active-view-transition-type()` | Different motion for deeper, back, sideways | 126 / 125 | 18.2 | 162 / 147 |
| `pageswap` / `pagereveal` events | Decide on each navigation what is named and which type plays | 124 / 123 | 18.2 (pageswap partial) | 162 |
| Navigation API, `navigation.activation` | Know where you came from and whether it was Back (`traverse`) to play the reverse | 102 | 26.2 | 147 |
| `<link rel="expect" blocking="render">` | Hold the first paint until the element being morphed has arrived | 124 | 18.2 | 162 |
| `view-transition-group` (nested groups) | Keep a clipped or nested element inside its parent during the morph | 140 | no | no |
| `element.startViewTransition()` (scoped) | Animate one panel without freezing the whole page | 147 | no | no |
| Same-document `document.startViewTransition()` | Animated changes inside one page (switch Cleaned/Written, open a source) | 111 | 18 | 144 |
| Speculation Rules (`<script type="speculationrules">`) | Prerender the next page on hover so it opens at once | 109 | 27.3 (beta) | preview, partial |
| `animation-timeline: scroll()` / `view()` | Tie motion to scrolling without JavaScript (progress line, a header that shrinks) | 115 | 26 | 159 |
| Anchor positioning (`anchor-name`, `position-anchor`, `position-try-fallbacks`) | Put a note or source card beside the words it belongs to, flipping when out of room | 125 (`position-anchor` 151) | 26 (27) | 147 (151); some partial |
| Popover API (`popover`) | Menus, source cards, hints in the top layer with light dismiss, no JS | 114 | 17 | 125 |
| Invoker commands (`<button command commandfor>`) | Open and close popovers and dialogs with no script | 135 | 26.2 | 144 |
| `@starting-style`, `transition-behavior: allow-discrete` | Animate something appearing from `display:none` (a drawer, a popover) | 117 | 17.5 / 17.4 | 129 (allow-discrete partial) |
| `interpolate-size`, `calc-size()` | Animate to `height:auto` (a stretchtext paragraph unfolding) | 129 | preview / no | no |
| `linear()` easing | Spring-like curves in plain CSS | 113 | 17.2 | 112 |
| CSS Custom Highlight API | Mark words (search hits, the passage a citation points to) without touching the DOM | 105 | 17.2 | 140 (`::highlight` 149) |
| `text-wrap: pretty` | Better paragraph endings in transcripts | 117 | 26 | no |
| `text-wrap: balance` | Even title lines | 114 | 17.5 | 121 |
| OKLCH, `color-mix()`, relative colour | One accent derived into tints of equal lightness per section | 111 | 15.4 / 16.2 | 113 |
| Container queries (size); `:has()` | A card adapts to its column, not the window; parent styles from state | 105 / 105 | 16 / 15.4 | 110 / 121 |
| `content-visibility: auto` | Skip rendering long off-screen transcript paragraphs | 85 | 18 | 125 |
| Document Picture-in-Picture | An always-on-top player window that survives page changes | 116 | no | 151 |

### Cited Findings
- Chrome's cross-document guide (https://developer.chrome.com/docs/web-platform/view-transitions/cross-document, read 2026-12-10)
  [docs]: both pages must opt in; `navigation: auto` covers Back/Forward (`traverse`) and same-origin link clicks, but not typing in
  the address bar, bookmarks or reloads; a navigation that takes over four seconds skips the transition with a TimeoutError;
  `pagereveal` must be registered in a classic, parser-blocking script in `<head>` (or marked `blocking=render`); types are not
  carried from the old page to the new, so the new page must set them itself; types clean themselves up after the transition, so
  they work with the back/forward cache. Direction is computed from `navigation.activation.from` and `.entry` (the guide's example
  compares page indexes to choose "forwards" or "backwards"). Render-blocking (`link rel=expect`) should be used sparingly because it
  delays first paint.
- Chrome's agent-facing guide (https://developer.chrome.com/docs/modern-web-guidance/guides/ui-behaviors/cross-document-transitions)
  wraps the opt-in in `@media (prefers-reduced-motion: no-preference)` and calls the feature a progressive enhancement. [docs]
- Interop 2026 (Rachel Andrew, web.dev, 12 Feb 2026, https://web.dev/blog/interop-2026): focus areas include cross-document view
  transitions, `blocking="render"`, `link rel=expect`, `:active-view-transition-type()`, anchor positioning, scroll-driven
  animations, `closedby` on dialogs, `popover="hint"`, the Navigation API, scroll snap. Firefox 147 (Jan 2026) added view transition
  types and `document.activeViewTransition` (https://developer.mozilla.org/en-US/Firefox/Releases/147). [docs]
- Speculation Rules (https://developer.chrome.com/blog/speculation-rules-improvements) [docs]: eagerness `immediate`/`eager` (at
  once), `moderate` (hover 200 ms, or pointerdown), `conservative` (pointer or touch down; the default for document rules). A simple
  static site can afford more eagerness. Prerender is same-origin by default (https://developer.chrome.com/docs/web-platform/prerender-pages).
  Inference: behind Cloudflare Access the site is one origin and the Access cookie travels with same-origin prerender requests, so
  prerendering should work; once the Access session expires, the prerender meets a redirect to the Access login and should simply be
  discarded. Not tested.
- Back/forward cache with `Cache-Control: no-store` (Barry Pollard, updated 9 Sep 2025,
  https://developer.chrome.com/docs/web-platform/bfcache-ccns) [docs]: Chrome lets such pages into the bfcache but evicts them on any
  cookie change or other authorisation change, and keeps them 3 minutes instead of 10. A page restored from bfcache gets `pageshow`
  with `persisted` true, not a new load, so scripts that resume audio must listen for it. [docs; the last sentence is standard
  behaviour, not from this page]

### Inferences
- The two features that change the site most are cross-document View Transitions (now in all three engines) and moderate-eagerness
  prerender in Chrome (the browser the family uses). Prerender removes the wait; the transition shows the connection.
- `view-transition-group` and scoped transitions are Chrome-only; build nothing that needs them.
- The four-second limit matters on a slow phone: a lecture page that waits on its audio or a big transcript will lose its
  transition, so the named elements must be in the first part of the HTML. [inference]


## 6. Keeping audio playing across page changes

### Options (2026)
| Option | How | Cost | Fit for this site |
|---|---|---|---|
| Persistent shell that swaps page content with fetch | Swup `data-swup-persist="key"` moves the element to the next page with its state (https://swup.js.org/api/markup) [docs]; Turbo `data-turbo-permanent` plus matching id (David Colby, 2021, https://dev.to/davidcolbyatx/doing-the-impossible-building-a-persistent-audio-player-in-ruby-on-rails-2o9l) [third]; Livewire `@persist` the same idea | The site becomes a single-page app in effect: every page script (follow.js, sources.js, canvas.js...) must re-initialise on swap; Back, scroll, focus and `?hl=` must be re-handled; large refactor | High risk for this codebase, which assumes full loads everywhere |
| Document Picture-in-Picture or a popup player | An always-on-top window holding the `<audio>` element; survives navigation in the opener | Chrome/Edge 116+, Firefox 151+, not Safari (BCD, Dec 2026) [docs]; needs a click to open | Good optional "keep listening while browsing" button on desktop Chrome; not on iPhone |
| Save and restore position | Already done (`yl-last-listen`, every 5 s; CLAUDE.md) | Audible gap on each page change; browser may block autoplay without a gesture on the new page | Base layer; keep |
| Cross-document view transition with the player bar named | `view-transition-name: player` on the bar on both pages makes it appear to stay put while the page changes | Cosmetic only: the sound still stops and restarts | Combine with restore for a near-seamless feel within the lecture's own pages |

Inference: for this site the honest choice is restore plus a named player bar (it looks continuous, costs little), with an optional
Picture-in-Picture player for long listening on a computer. A fetch-swapping shell is what respected podcast and music sites use,
but it would rewrite the site's foundations. Note that the back/forward cache restores a page with its audio paused at the same
place (`pageshow` with `persisted`), so Back to a lecture can resume instantly. [inference from docs above]


## What this means for the lectures site

1. Turn on cross-document View Transitions site-wide inside `@media (prefers-reduced-motion: no-preference)`; test that every page
   still works with it off. Now in Chrome 126+, Safari 18.2+, Firefox 162+ (section 5).
2. Give the moving pieces stable names on both pages: the lecture title, the step bar and the player bar (`view-transition-name`),
   and set the card's name only on the card that was pressed (`pageswap`). Test: from All lectures, the pressed card's title lands on
   the lecture title with no second copy flashing (Family's "no redundant animation"; Material container transform).
3. Deeper = the card grows into the page in 300 to 400 ms with a decelerating curve; Back = the reverse into the same card, at the
   same scroll place, detected from `navigation.activation` as a `traverse` with a "back" type (sections 2, 5; Apple symmetric paths).
4. Steps of one lecture (Listen, Article, Audio, Publish) slide along x by about 20 to 30 px in 250 ms, leftward step moves left;
   unrelated tabs fade through in 150 to 200 ms with no shared element (Material shared axis and fade through; Family).
5. Nothing that is done many times a session animates: play, seek, speed, filter, next paragraph, keyboard shortcuts respond in under
   100 ms with at most a 100 to 160 ms press response (Kowalski, Rauno, Apple "response", Carbon 70 to 120 ms).
6. Overlays (source card, Added drawer, menus) open from their trigger at scale 0.96 and opacity 0, 150 to 250 ms for popovers, up to
   about 400 ms for drawers with cubic-bezier(0.32, 0.72, 0, 1); exit faster than enter; never from scale 0 (Kowalski; Liquid Glass).
   Build them on the Popover API and invoker commands, with `@starting-style` for the entrance.
7. One floating layer only: the menu and player may float over content (translucent if wanted); cards, transcript and sources never
   get glass, and nothing glass sits on glass (Apple "Meet Liquid Glass"; Linear's restrained glass).
8. Prerender on intent: a speculation rule with `"eagerness": "moderate"` for same-origin lecture and editing links (hover 200 ms or
   pointerdown). Test on the live site in Chrome DevTools that a prerendered lecture opens with its transition and that an expired
   Access session does not break it (section 5; untested inference).
9. Keep each page's named elements in the first screen of HTML so the transition starts within Chrome's 4-second limit on a slow
   phone; do not add `blocking=render` without measuring (Chrome docs).
10. Every AI-made thing (chapter, index entry, idea, story, cleaned paragraph) opens its proof in one press: the lecture paragraph
    with the words highlighted by the Custom Highlight API and the audio cued, beside the page, not instead of it (NotebookLM; the
    first-screen demo for the donor; Saarinen's workbench).
11. Show text at more than one level at once: a chapter's one-line summary, opening to its paragraphs, opening to the source, with
    the outer level still visible (Wattenberger's fish-eye). Animate the unfolding with `interpolate-size` in Chrome and plain
    appearance elsewhere (Safari and Firefox lack it).
12. Edits stay visible and reversible: struck through, not erased; Undo for anything that can be put back (Descript "Ignore";
    Vercel optimistic update with Undo). For the rabbi judging the service, this is the proof the tool respects his words.
13. Audit the look against the named defaults: if the ground is within a few units of #F4F1EA with a serif display and a warm accent,
    or the layout is hairline-ruled broadsheet columns, change at least one axis deliberately and write down why (the frontend-design
    skill's three clichés, section 4). The live Warm paper #F6F4EF fails this test today.
14. Keep audio continuous by restoring position and naming the player bar so it holds still across lecture, article and audio pages;
    offer Document Picture-in-Picture as an optional desktop "keep playing" window; do not convert the site to a fetch-swapping shell
    (section 6).
15. Never more than about 500 ms for any transition, and every transition can be cut short by another click or Back (Material,
    Kowalski, Vercel "interruptible", Apple redirection).

## Gaps and limits of this pass
- Not read as primary sources: linear.app/method, m3.material.io pages (JavaScript only), Perplexity and Elicit citation design,
  tldraw's AI experiments, The Browser Company (Arc, Dia), Things, Craft, Raycast, iA, Paco Coursey, Josh Comeau, Nanda Syahrasyad,
  Mariana Castilho, Brian Lovin, Jordan Singer. Their absence does not change the rules above, which rest on the sources that agree.
- Apple's spring numbers from the 2018 talk are from a third-party write-up, not confirmed.
- Support data are from MDN's compatibility data of 10 Dec 2026 and caniuse of 7 Dec 2026; caniuse still marks Firefox's
  cross-document support partial, MDN says full from 162. Nothing here was tested on the family's devices.
