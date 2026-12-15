# Updating the lab

Mendel will say "update the design lab" from time to time. The lab is only as current as the last time it read his projects.

## Where his design decisions are recorded
| Project | Where to look |
|---|---|
| Rabbi Yaffe lectures (`yaffe-lectures`) | `CLAUDE.md` (dated sections), `notes/handoff.md` (newest dated sections), `notes/design-lab-second-pass.md`, `notes/reports/`, `lab/` |
| Whole Village (`whole-village`) | `NOTES.md` (dated sections), `HANDOFF.md`, `lab/RESEARCH.md`, `lab/` |
| Digital Courtyard (`Towards-a-digital-courtyard`) | `HANDOFF.md`, `README.md` |
| Visible Connection Browser (`visible-connection-browser`) | `CONCEPT_MAP.md` (his words per feature), each `feature.json` |
| Parent pods (`parent-pods`) | `mosaics/HANDOFF.md`, `mosaics/README.md` |
| Mosaic (`Mosaic`) | `CLAUDE.md`, commit messages |
| Any new project | Its CLAUDE.md, NOTES or handoff file, and its `lab/` |

Add a row for every new project that uses the lab (also in `projects/README.md`).

## The steps
1. Read `LAST-UPDATE` for the date of the last update.
2. Run `tools/harvest.sh <folder holding the project clones> <date>`: it lists every dated section and every changed design file
   since that date, per project.
3. For each decision found, with his words:
   - a new belief or a change to one goes in `PHILOSOPHY.md`, quoted with project and date;
   - a new or changed rule goes in `RULES.md`, with its test and what it rests on;
   - a correction about how to work goes in `OWNER.md`;
   - every one gets a line in `EVOLUTION.md` under its month.
   Newer beats older: when a decision replaces an older one, change the older text and say so, do not leave both.
4. New research notes and measurements: copy into `research/` (notes and numbers only; no pictures from the books, no
   screenshots of other people's sites).
5. Anything a project built that would help every lab (a new option pattern, a better check) goes into `kit/` or `tools/`,
   made project-agnostic, and is run once on `kit/example.html`.
6. Write the new date in `LAST-UPDATE`, commit, push, and tell him in a few lines what changed in the lab.
