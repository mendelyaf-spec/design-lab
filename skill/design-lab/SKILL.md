---
name: design-lab
description: Run Mendel's design lab on a new project or on one section of an existing one (a first screen, a menu, moving between layers, colour, a shared canvas), or update the lab from his latest decisions.
---

# Design lab

Mendel's design philosophy, its evolution and his working lab live in the private repository `mendelyaf-spec/design-lab`.
Clone or read it before any design work. Project instructions (a CLAUDE.md, NOTES.md) win wherever they disagree with it.
For building a chosen design into a live site, his `design-overhaul` skill applies as well.

## Read first, in this order
1. `PHILOSOPHY.md`: the ten beliefs (a centre that holds still; visible connection, never wipe the slate clean; the whole
   unfolds and anyone can enter at any stage; depth one set at a time; one mark, one errand; colour found, not chosen;
   modern but not generic AI; two people rarely online together; growth, never loss; show, then choose by looking).
2. `OWNER.md`: how he decides and how he wants the work done.
3. `RULES.md`: the rules with their tests. Every option is judged by them.
4. `PROCESS.md`: the steps of a lab round.
Only then the project's own notes, and `research/` for the evidence behind a rule.

## When he asks for a lab on a section, or a new project
Follow `PROCESS.md`:
1. Pull; read the project's notes; write the section, its audience and what must not change in one sentence each.
2. Ask only the questions that change the work, once; start on the likeliest answers.
3. Reuse `research/` before searching again. New strands write their notes as they go. Ask him how to pace helpers.
4. Copy `kit/` into the project as `lab/kit/` (hub as `lab/index.html`). One lab page per proposed change, two to five working
   options, "today" as one of them, choices in the address, the Why drawer filled with research and rules passed and failed.
5. Prove it before he looks: `tools/sweep.cjs` on every lab page; `tools/back-check.cjs` on anything with layers;
   `tools/still-check.cjs` and `tools/colour-check.cjs` on anything that proposes a look. Look at every screenshot yourself at
   both widths. Say what was not tested.
6. Give him one link (the hub). Record his choice with his words and the date in the project's notes, the same turn.

## When he says "update the design lab"
Follow `UPDATING.md`: collect every design decision recorded in his projects since the date in `LAST-UPDATE`, fold each into
`PHILOSOPHY.md`, `RULES.md`, `OWNER.md` and `EVOLUTION.md` (newer beats older; say what changed and what it replaces), copy any new
research notes into `research/`, improve the kit and tools with what the projects built, then update `LAST-UPDATE` and push.

## Never
- Spend money, make anything public, or save to a project's real data from a lab page.
- Ask him design questions in the abstract, or ask him to look before you have checked it yourself.
- Delete a lab page he has seen; mark what he chose instead.
