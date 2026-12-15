# Design lab

Mendel's design philosophy, how it evolved, and a working lab that can be carried into any project: a new one, or one section of
an old one. Built 2026-12-15 from everything done in his six projects (Mosaic, the Digital Courtyard, Parent pods, the Visible
Connection Browser, the Rabbi Yaffe lectures site, the Whole Village). Updated when he asks (`UPDATING.md`; last: `LAST-UPDATE`).

Private. Nothing here costs money.

## What is in it
| | |
|---|---|
| `PHILOSOPHY.md` | The ten beliefs, in his words, with where each came from |
| `EVOLUTION.md` | How the thinking changed, project by project, May to December 2026 |
| `RULES.md` | The rules every option is judged by, each with a test (first screen, moving between layers, working together, still pages, colour) |
| `PROCESS.md` | How a lab round runs, on a new project or one section of an old one |
| `OWNER.md` | How he decides and how he wants the work done |
| `UPDATING.md` | How the lab is brought up to date from his projects |
| `kit/` | The parts of a lab page: `palettes.css` (seven measured palettes), `lab.css`, `lab.js` (the strip, options in the address, the Why drawer, greyscale, motion speed), `hub.html` (the lab's front page), `example.html` (a full example: three ways a quoted source can open), the two typefaces (OFL) |
| `tools/` | The checks: `sweep.cjs` (every page six ways), `back-check.cjs` (the way back), `still-check.cjs` (type, column, radii, boxes), `colour-check.cjs` (colour against Alexander's plates, on a page or a photograph), `shoot.cjs` (pictures at both widths), `harvest.sh` (what changed in the projects since the last update) |
| `research/` | The evidence: the December reports, twelve strands of notes, and the measurements (Alexander's colour plates, award-winning sites, the watched transitions). Notes and numbers only |
| `skill/design-lab/SKILL.md` | The skill that tells any Claude session to use this lab |
| `projects/` | Which projects use the lab, and where their lab pages are |

## Using it
Say to Claude, in any project: **"run the design lab on <the section>"**, or for a new project **"start this with the design lab"**.
Claude follows `PROCESS.md`: reads the philosophy and the project's notes, asks a few questions once, puts lab pages with
options into the project under `lab/`, checks them at computer and phone width, and gives you one link.

Say **"update the design lab"** to fold your latest decisions from every project into it.

## Running the tools
They need Node and Playwright (`npm i -D playwright` and `npx playwright install chromium`, once). Serve the project's folder
(`python3 -m http.server 8000`), then for example:

```
node tools/sweep.cjs http://127.0.0.1:8000/lab/ index.html example.html
node tools/back-check.cjs "http://127.0.0.1:8000/lab/kit/example.html?o=A" --click "[data-src=s1]" --watch "#p2"
node tools/still-check.cjs http://127.0.0.1:8000/lab/kit/example.html --reading .reading
node tools/colour-check.cjs http://127.0.0.1:8000/lab/kit/example.html
node tools/colour-check.cjs --image a-photograph.jpg
```
