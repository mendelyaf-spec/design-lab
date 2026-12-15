# How a lab round runs

A lab round takes one part of a project (a whole new project, or one section of an old one: a menu, a first screen, a way of
moving between layers, a colour scheme, a shared canvas) and ends with Mendel choosing by looking. It works the same on any
stack: the lab pages are plain HTML files that sit in the project under `lab/` and load the kit.

## 0. Before anything
- Read the project's own notes first (its CLAUDE.md, NOTES.md, handoff). The project's rules win over this lab's.
- Pull the latest; check no other session is working on the same pages (two sessions on one page lost work twice in December).
- Write down the **section** in one sentence, the **audience** of that section, and what must not change.

## 1. Ask at most a few questions, once
Ask only what changes the work. The questions that mattered before:
- Who is this screen for? (He answered "a donor who needs to be impressed", then "other rabbis", then "show me both versions".)
- What plays the part of the timeline here? (For the lectures site, "a lecture's path to publication".)
- How much may the lab change? ("Literally anything.")
- Where do the lab pages go? (Under `/lab/` on the project's own site, private.)
Start on the most likely answers while waiting.

## 2. Research, by strand
Reuse what is in `research/` before searching again. Add a strand only where the section needs something new, and write each
strand to its own notes file as it goes (sessions lose memory). The strands used so far:
1. Award-winning layered sites, opened in a real browser (never disguised; Awwwards refuses robots: read its lists through a reader).
2. Their transitions watched frame by frame; their code's timings counted.
3. Visible connection: Nelson and the lineage.
4. Ink & Switch (Muse, Capstone, Upwelling, Patchwork, local-first, malleable software).
5. Collaborative software (Figma, tldraw, Gutwin and Greenberg).
6. Alexander, Book 1 (fifteen properties) and Book 2 (process) for still pages and transitions.
7. Alexander, Books 3 and 4 for colour, and the colour plates measured.
8. Precedents in the project's own domain (for the lectures site: archives and audio with text).
Say plainly what was seen and what was only read. Mark your own analogies as yours.
**Pacing:** many helpers at once used up his allowance in under an hour, twice. Ask him how to pace it; two at a time is the default.

## 3. Proposals as options
For each proposed change, two to five options that actually work, on a lab page, with:
- the choice carried in the address (`?o=B`, several at once allowed: `?o=A,C`), so a link shows exactly what he saw;
- the real content of the project, not invented text, wherever it exists;
- the research behind each option one press away (the Why drawer), and which rules it passes and fails;
- a label for "today" so the current state is one of the options.
Use the kit (`kit/`). Palettes from `kit/palettes.css`, or a new one measured against the rules in `RULES.md` E.

## 4. Prove it before he looks
- `tools/sweep.mjs` over every lab page: computer width and phone width, reduced motion, no page transitions: no errors,
  nothing wider than the screen, no request to another site.
- `tools/back-check.mjs` on any page with layers; `tools/still-check.mjs` and `tools/colour-check.mjs` on any page that
  proposes a look. Put the numbers on the page.
- Look at every screenshot yourself at both widths. Say what was not tested (a real phone, Safari, Firefox, a screen reader).

## 5. Show him
- One link that leads to everything (the hub, `kit/hub.html`), each page with its state.
- Then stop and let him look. Do not ask design questions in the abstract.

## 6. Record his choice, the same turn
- His words and the date in the project's notes, and the choice in the lab page (mark the chosen option).
- What he did not choose stays on the lab page; nothing is deleted ("don't get rid of the lab pages").
- If his choice teaches something general, add it to this lab: `PHILOSOPHY.md`, `RULES.md`, `EVOLUTION.md`, `OWNER.md`.

## 7. Build it into the project
Follow the project's own rules and his `design-overhaul` skill: shared parts first, everywhere or nowhere, remove what it
replaces, one push when the pieces depend on each other, prove it on the built site before the push.

## Starting a new project from the lab
1. Run `tools/new-lab.sh <project folder>`: it copies the kit to `lab/kit/`, makes the hub at `lab/index.html` and a blank `lab/NOTES.md`.
2. Fill in `lab/NOTES.md`: what the project is, its centre (what holds still), its audiences, its layers, who works on it together.
3. Run a first round on the first screen and the move between layers, using the defaults below, and let him choose.
Defaults until he chooses otherwise: one serif to read and one sans for controls; ink-and-paper chrome; a measured palette
(Martinez is the only one inside the plates' ranges); motion 120 / 200 / 300 / 450 ms; a trail at the top left; an address for
every state; nothing on the first screen that pops up.

## Using it on one section of an old project
1. Run `tools/new-lab.sh <project folder>` if the project has no `lab/kit/` yet (it never overwrites an existing `lab/index.html`). Lab pages for the section go in `lab/<section>/`.
2. Take pictures of the section as it is today (`tools/shoot.mjs`) and measure them (`tools/colour-check.mjs`,
   `tools/still-check.mjs`): today is always one of the options, judged by the same rules.
3. Proposals load the project's own data where they can, read-only. A lab page never saves anything to the project.
