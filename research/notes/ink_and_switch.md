# Ink & Switch: layered navigation, visible connection, canvases, collaboration and history

How this was read (10 Dec 2026): every page was fetched through WebFetch, which returns a model-made digest of the page, not the raw text. Where a digest said a page does not cover something, I say so rather than fill in. I also looked at three pages as drawn (Muse, Upwelling, Patchwork diff entry) in a headless browser; they are plain long-form essays with a narrow side column of notes and embedded videos/figures, which matters for the "side notes" question (see Gaps). All paraphrased; no passages copied.

## Inventory (what exists, and how much I read)
| Piece | Year | What it is | Read |
|---|---|---|---|
| [Muse](https://www.inkandswitch.com/muse) | 2019 | iPad studio: nested boards, continuous zoom, shelf, excerpts that link back | full (digest) + viewed |
| [Capstone](https://www.inkandswitch.com/capstone) | 2018 | tablet thinking tool, Muse's precursor | full (digest) |
| [Slow software](https://www.inkandswitch.com/slow-software) | 2018 | opinion piece: how much delay people notice, measured | full (digest) |
| [PushPin](https://www.inkandswitch.com/pushpin) | 2020 | local-first mixed-media boards, per-card documents, team use | full (digest) |
| [Upwelling](https://www.inkandswitch.com/upwelling) | 2023 | writing: private drafts, layers, shown changes | full (digest) + viewed |
| [Embark](https://www.inkandswitch.com/embark) | 2023 | outline notebook with linked map/calendar views | full (digest) |
| [Potluck](https://www.inkandswitch.com/potluck) | 2022 | plain text turned gradually into tables and computed values | full (digest) |
| [Peritext](https://www.inkandswitch.com/peritext) | 2021 | merging rich-text formatting between collaborators | full (digest) |
| [Local-first software](https://www.inkandswitch.com/essay/local-first) | 2019 | seven ideals and case studies | full (digest) |
| [Malleable Software](https://www.inkandswitch.com/essay/malleable-software) | 2025 | gentle slope from use to modification | full (digest) |
| [Universal version control](https://www.inkandswitch.com/universal-version-control/) and [Patchwork notebook, 2024 book, entries 01-11](https://www.inkandswitch.com/patchwork/notebook/2024-version-control/) | 2024 | version control for writers and other creatives | overview + entries 01-07, 09-11; entry 08 (Automerge internals) not read |
| [Patchwork account history](https://www.inkandswitch.com/patchwork/notebook/account-history) | 2026 | timeline of what you opened and when | full (digest) |
| [Crosscut](https://www.inkandswitch.com/crosscut) | 2022 | pen tool for dynamic drawings with nested parts | full (digest), brief |
| [Inkbase](https://www.inkandswitch.com/inkbase) | 2022 | sketching with live behaviour on the same canvas | brief |
| [Backchannel](https://www.inkandswitch.com/backchannel) | 2021 | account-free private connections between trusted people | brief |
| [Tenfold story page](https://www.inkandswitch.com/project/tenfold/story/) | 2026 | anniversary project (Playground) | read; little relevant |
| [Patchwork project page](https://www.inkandswitch.com/project/patchwork/) | 2024-26 | landing page | read; no findings on it |
| Metamuse: [ep. 46 Industrial research](https://museapp.com/podcast/46-industrial-research), [ep. 61 Listener questions 2](https://museapp.com/podcast/61-listener-questions-2), and Muse's [nested boards page](https://podcast-preview--muse-website.netlify.app/how/nestedboards) | various | the makers explaining decisions | read (digests with timestamps) |
| Progressions (2026) | 2026 | chord tool and tool composition | read; not relevant |
| Not read at all: Cambria, Pixelpusher, Untangle, End-user programming, Backstitch, Jacquard, Keyhive/Beehive, the newsletter dispatches, entry 08 | | | |

## Navigation without jumps (Muse and Capstone)

### Takeaway
Muse removed the idea of "opening" a board: you zoom toward it and the interface answers every pinch at once, marks depth with a haze, and always lets you pinch back. Its persistent companion is the shelf. Their honest conclusion elsewhere is that a pure zoom space gets you lost at scale and needs search and a map.

### Cited Findings
- Boards hold mixed-media cards and nest inside boards; the outermost board is a zoomed-out view of all your work, so projects sit in the same hierarchy as everything else; boards double as documents and folders. A new nested board is made by pulling from the screen edge, with no setup or naming. — [Muse](https://www.inkandswitch.com/muse), [nested boards](https://podcast-preview--muse-website.netlify.app/how/nestedboards)
- Zoom is continuous: the screen responds to each pinch immediately, then settles at a stable level when the fingers lift. No discrete jumps, so you can zoom partway and roll back. — [Muse](https://www.inkandswitch.com/muse)
- Depth is marked by a haze: the farther a board, the darker it is; the haze animates during zoom and fades as the board nears top level. Nothing is "opened" or "closed": content is there when near and effectively gone when far. — [Muse](https://www.inkandswitch.com/muse)
- Going back: the pinch back always undoes the move. Entering a source is a "peek" by default: lift the stylus and you return; scroll with a finger and you stay. Capstone found the peek reversal an unplanned benefit. — [Muse](https://www.inkandswitch.com/muse), [Capstone](https://www.inkandswitch.com/capstone)
- The shelf is the one thing that stays on screen at every level. It is summoned and dismissed by a swipe (in Capstone, dragged up from the bottom edge), holds several items so it works as a visible copy-paste buffer where you choose a subset, receives web clippings, and can be zoomed to give a split screen. — [Muse](https://www.inkandswitch.com/muse), [Capstone](https://www.inkandswitch.com/capstone)
- Targets: Muse 120 frames per second, "no spinners, no waiting", instant document opening, no press-and-hold. Capstone: sustained 60 fps and under 50 ms for most operations, measured with an embedded frame counter; it hit 60 fps much of the time but the engineering effort looked out of proportion. — [Muse](https://www.inkandswitch.com/muse), [Capstone](https://www.inkandswitch.com/capstone)
- Rejected: chrome (palettes, buttons, menus; aim of full screen for content, though Capstone ended up with a palette it disliked); modes (a hotspot switch made people forget the mode, a toggle caused ink/erase errors, a two-finger mode was uncomfortable); confirmation dialogs and long-press menus (slow); creation ceremony (plus buttons, format choices) in favour of instant blank boards; a thumbnail sidebar (called a no-man's land, replaced by a separate overview); Kindle-style highlights that merge annotation and excerpting. — [Muse](https://www.inkandswitch.com/muse), [Capstone](https://www.inkandswitch.com/capstone)
- Capstone: items show their content rather than titles, viable with enough summary information but untested at scale; boards encouraged hierarchical organisation. — [Capstone](https://www.inkandswitch.com/capstone)
- Motion: mobile-style transitions made the app feel alive and let people move fast with confidence; but the web stack made continuous transitions such as zoom very hard, and they suggested game-style continuous rendering of the whole archive as one world. — [Capstone](https://www.inkandswitch.com/capstone)
- The makers, later, in the product's life: infinite canvases carry a real risk of becoming lost; pinch is ambiguous (zoom inside a board, or move up a level), so a toggle or detent was floated; a map view was suggested for jumping far; zoom was judged too big to bolt on and needs holistic design; search is wanted mainly as navigation (teleport to a known item) but can feel jarring next to walking the space; they proposed a persistent "search card" that stays on the board and can be saved. — [Metamuse 61](https://museapp.com/podcast/61-listener-questions-2)
- Strict hierarchy hurts findability, so users want the same board in several places (linking being built); the team noted power users rarely used links because spatial memory ("I know where it lives") works; people hide stressful boards off-screen, use size and position as importance, and let finished work sink into archive boards; undo stopping after moving between boards confused users. — [Metamuse 61](https://museapp.com/podcast/61-listener-questions-2)
- Muse's own page says findability comes from layout, not names or tags, and the digest notes it does not discuss very large workspaces. — [nested boards](https://podcast-preview--muse-website.netlify.app/how/nestedboards)
- The Muse essay itself describes no search or retrieval and says full real corpora are needed to judge zoom for document management; it admits text cards break the spatial model, spatial UIs do not translate to phones, delete is too easy (suggests an archive), and copy is ambiguous between value and reference. — [Muse](https://www.inkandswitch.com/muse)

### Inferences
- The two "no jumps" ingredients that cost nothing in a static site are the invariant (the same gesture always returns you to where you were) and the haze/dim for the outer layer. The continuous zoom itself is what the web made hard.
- "Peek" (return on release, stay if you act) is a transferable rule for a card-to-lecture jump: a quick look comes back by itself, a real action keeps you there.
- Muse's own later admissions (lost on infinite canvas, need for search and a map, no names) argue against a canvas as the only way to find a lecture; the archive's lists and indexes should stay.

### Gaps
- Capstone's digest says no explicit depth marker or back control; Muse's haze appears to be the later answer, but I did not find a Capstone-vs-Muse comparison.
- I could not see the real motion (videos on the pages), only text.

## Visible connection: excerpt to source, view to view

### Takeaway
Ink & Switch's mechanisms are: an excerpt that is a first-class card knowing its source with a marked jump and a two-step return (Muse); several views reading one shared outline with hover sync (Embark); and results that appear as marks back in the original text (Potluck).

### Cited Findings
- Muse: pressing a dot on an excerpt jumps to the source PDF page with the excerpted area highlighted; the first pinch-back goes to the document overview and the second to the page you came from; excerpt is text for text and a picture for snapshots. — [Muse](https://www.inkandswitch.com/muse)
- Capstone clippings are frozen copies of web pages (scripts and network off) and the digest finds no link-back; screenshot clipping lost searchability, with OCR proposed. — [Capstone](https://www.inkandswitch.com/capstone)
- Embark: hovering or focusing an item syncs the outline and the map; a colour or icon set by direct manipulation is written into the outline and inherited by everything beneath; a map or calendar can be embedded inline under a single day or opened beside; the design rule is that views coordinate through the shared outline and not directly with each other. — [Embark](https://www.inkandswitch.com/embark)
- Embark: a calendar overlays weather and opening hours because both are stored as time ranges in one data layer. Unresolved: newcomers cannot tell which properties views read. — [Embark](https://www.inkandswitch.com/embark)
- Potluck: a search underlines matches in the note and fills a table in a side panel, rerunning as text changes; computed values come back as overlays above, beside or replacing the original text in a distinct colour while the text stays editable. — [Potluck](https://www.inkandswitch.com/potluck)
- Inkbase: marks generated by a program use a distinct "computer voice" look so they are not confused with the person's ink; separating layers after the fact adds chrome and modes. Live feedback showing spatial connections helped users follow a simulation. — [Inkbase](https://www.inkandswitch.com/inkbase)
- Crosscut: a nested part gets a dashed boundary and hides its internals while its visible marks stay reachable from outside, so inner and outer share one workspace. The essay does not describe synchronised views. — [Crosscut](https://www.inkandswitch.com/crosscut)
- PushPin: the same card can live on several boards; a card's content type decides how it renders in each context. — [PushPin](https://www.inkandswitch.com/pushpin)
- Patchwork universal comments: a comment stores a "pointer" into the document (a cell range, a text span, a set of shapes); the same pointers also drive diff highlighting. How pointers survive edits is not explained. — [Universal comments](https://www.inkandswitch.com/patchwork/notebook/2024-version-control/11/)

### Inferences
- A card that is an excerpt should carry its source address, a highlight in the source on arrival, and a back path with the same number of steps as the way in.
- Sharing a single store and letting each view read it (Embark's rule) suits a lecture whose transcript, article and podcast are three views of one thing.
- Their "distinct voice" for machine-made marks maps to Claude-made versus Mendel-made words; the site already colours authors.

### Gaps
- No Ink & Switch piece I read draws an animated line between an excerpt and its source; the connection is highlight-on-arrival or hover-sync. The figures were not inspected.

## History made visible (Upwelling, Patchwork)

### Takeaway
They found that automatic always-on tracking with a toggle, margin or glyph-based diffs, a thin "where did things change" bar, and AI-written one-line summaries are the best ways to grasp how prose grew; Git-style branch dependence and track-changes density confused writers.

### Cited Findings
- Upwelling: all edits tracked automatically; a "Show Changes" switch; insertions get a light background, deletions a small mark with the text on hover (avoiding strikethrough clutter); one colour per author; a stack menu compares the current draft with any earlier layer ("what changed since a given point"); the draft menu lists name, creator and change count. — [Upwelling](https://www.inkandswitch.com/upwelling)
- Upwelling findings: always-on tracking let writers choose how much history to see; drafts grouped related changes; heavily edited text was hard to read in track-changes style (a dyslexic fiction writer accepted everything before reading); a Git-style dependent-draft model confused users and was dropped; single-author drafts forced new drafts for a typo and were dropped. No participant counts or metrics are given. — [Upwelling](https://www.inkandswitch.com/upwelling)
- Patchwork dynamic history: every keystroke saved; history can be grouped by author or by time; those few groupings cover most needs; manual milestones are still needed because auto-save alone does not show what mattered. — [Entry 03](https://www.inkandswitch.com/patchwork/notebook/2024-version-control/03/)
- Patchwork diffs: common prose diffs are noisy and give no overview. Favourites were a full-document view with additions highlighted and deletions as a glyph that reveals text on hover, and a margin gutter showing replacements as "before to after"; of summary views, the "minibar" (a thin strip showing where in the document changes fall, with section names above) was the favourite and helps most in long documents; word or sentence counts beat character counts; a circles view was disliked but told one big edit from many small ones. — [Entry 04](https://www.inkandswitch.com/patchwork/notebook/2024-version-control/04/)
- Edit groups: people edit one shared copy; afterwards they group edits and add a reason; the owner need not approve but can see the rationale and revert. Useful as an undo not tied to order; unclear whether grouping is a common need. The team calls this "formality on demand" and found Google Docs suggestion mode and Upwelling too rigid. — [Entry 05](https://www.inkandswitch.com/patchwork/notebook/2024-version-control/05/)
- Branches for writers: low ceremony, picker top left, default is editing main so a recipient need not understand branches, retroactive branch from what you already typed with hover showing what would move, merging deletes the branch, naming optional or by AI, no branch-of-branch. Used by the team on their own posts and to send a coauthor a link to a branch. — [Entry 06](https://www.inkandswitch.com/patchwork/notebook/2024-version-control/06/)
- History as chat: a timeline with an AI-written summary per edit, informal notes, a merged branch shown as one prominent item, milestones, slash commands. Used for weeks. The AI summaries were the most useful way found to grasp writing edits at a high level, better than their diff visuals; chat is a light way to annotate; showing a merged branch as one item encouraged using branches. Problems: how history comments relate to in-document comments; the timeline does not show branch structure. — [Entry 09](https://www.inkandswitch.com/patchwork/notebook/2024-version-control/09/)
- AI as a collaborator: a bot proposes edits on a branch, appears as a user in history, may leave rationale comments that helped judge edits; useful for style guides and cleaning voice transcripts; no failure cases reported. — [Entry 07](https://www.inkandswitch.com/patchwork/notebook/2024-version-control/07/)
- Beyond prose: branching and timeline moved to a drawing tool and a spreadsheet cheaply; diffs and comments needed per-domain work; LLM summaries were less clearly useful for visual edits. — [Entry 10](https://www.inkandswitch.com/patchwork/notebook/2024-version-control/10/)
- Account history (2026): a browser-history-like timeline of what you opened, plus a notebook view paging through past sessions with documents as they were then; people find things by remembering context (when, what they were doing), more than by title; offer several ways in; sidebar pinning clutters; search should cover contents. — [Account history](https://www.inkandswitch.com/patchwork/notebook/account-history)
- Trellis (their Trello-like) found that a change history and "time travel" view helped users understand merged edits. — [Local-first](https://www.inkandswitch.com/essay/local-first)

### Inferences
- "What changed since I was last here" is not a feature they report building as such; the nearest pieces are Upwelling's compare-with-an-earlier-layer and the minibar. A visit-stamped baseline plus a minibar is my synthesis, not their finding.
- For readers (not editors), the gentlest forms were the ones that need no concepts: hover-to-reveal, a thin map of where changes are, a plain sentence per change.

### Gaps
- No participant numbers, study durations or formal results appear in any of these pieces; findings are the team's own use plus interviews. Entry 08 (Automerge internals) was not read.

## Collaboration among a few trusting people

### Takeaway
They separate private drafting from sharing, treat the past as the main channel for people who are not online together, and keep presence ephemeral and minimal.

### Cited Findings
- Writers dislike being watched mid-draft and work around it by copying text elsewhere or going offline; the answer was private drafts offered when ready, anyone may merge, social convention instead of permissions. — [Upwelling](https://www.inkandswitch.com/upwelling)
- Presence was a separate ephemeral channel, not part of the saved record; even basic presence gave a sense that others were online; scroll position stayed per device. — [PushPin](https://www.inkandswitch.com/pushpin)
- Async via an always-on "storage peer" (a small device) so a colleague's board is reachable while their laptop is closed; sharing means holding a link and cannot be revoked without a new link. — [PushPin](https://www.inkandswitch.com/pushpin)
- Users rarely met conflicts, partly because collaborators coordinate; cloud peers help discovery and bridging. — [Local-first](https://www.inkandswitch.com/essay/local-first)
- Peritext: writers want private space to experiment, branches merged later or never; keep an operation log; show conflicts as an annotation to review rather than silently picking; the prototype could not yet show differences, which the authors call essential for async work. — [Peritext](https://www.inkandswitch.com/peritext)
- Backchannel: suits small trusted groups; people share access in a live moment (a link on a call); reviewers do not see each other's comments by default; contact names are private to the namer; in trials people were pleased not to need accounts and some were unsure how to add a contact. — [Backchannel](https://www.inkandswitch.com/backchannel)
- Team practice: projects get a short show-and-tell every other week. — [Metamuse 46](https://museapp.com/podcast/46-industrial-research)

### Inferences
- With two people rarely online together, the "since you were last here" and "offered when ready" ideas matter more than cursors.
- Permission-free merge by social convention fits father and son; it would need rethinking for students.

### Gaps
- The Capstone digest says real-time collaboration was never fully realised; I found no report of a trial with more than the lab's own people.

## Latency and feel; what transfers to a static site

### Takeaway
Latency decides feel; thresholds cluster near 100 ms for an action and single digits to tens of milliseconds for dragging. Their way of reaching it is local data, which a static site only partly shares.

### Cited Findings
- Finger drag lag is noticed around 2-11 ms; finger tap about 69 ms on average; mouse drag 34-137 ms (mean 65); roughly 100 ms or less avoids a perceived delay; visual reaction about 220 ms. — [Slow software](https://www.inkandswitch.com/slow-software)
- Measured examples: a Slack channel switch on an iPad about 220 ms with no network; news article loads about 3,000-4,400 ms; a search result about 1,000 ms; terminal commands near 500 ms "distractingly slow". Causes named: input hardware, display refresh, garbage-collection pauses (about 10 ms eats a drag budget), deliberate UI delays, ads and trackers. — [Slow software](https://www.inkandswitch.com/slow-software)
- Local-first ideal: the main copy lives on the device so actions do not wait for a server; sync runs quietly. PushPin aimed at 16 ms (a 60 Hz frame). — [Local-first](https://www.inkandswitch.com/essay/local-first), [PushPin](https://www.inkandswitch.com/pushpin)
- Muse team: with local data, search results could come within tens of milliseconds. — [Metamuse 61](https://museapp.com/podcast/61-listener-questions-2)

### Inferences
- The digest says Slow software does not make the "physical" argument in so many words; that link is mine: direct manipulation under about 100 ms.
- Transfers: keep the interface state (positions, open layers, scroll, filters) in the browser and answer from memory or cache first, write to the server in the background; pre-load the next likely lecture data; never block a transition on a fetch. Does not transfer: instant data for things not yet downloaded, offline merging, peer sync. The site already has this partly (offline pack, local copy of a project).

### Gaps
- I did not find a number for page-to-page transitions on the web specifically.

## Their warnings

### Takeaway
The recurrent failures: modes and chrome creeping back; spatial layouts that cannot be found again or used on a phone; history tools that need version-control vocabulary; and automatic merging that still needs people.

### Cited Findings
- Modes and palettes crept back into Capstone despite the aim to avoid them. — [Capstone](https://www.inkandswitch.com/capstone)
- Muse: text cards break the spatial model; phones do not suit spatial interfaces; hard deletes too easy. — [Muse](https://www.inkandswitch.com/muse)
- PushPin: indexing and search, showing that peers saw different updates, access revocation, and many tiny documents were weak points. — [PushPin](https://www.inkandswitch.com/pushpin)
- Upwelling and Patchwork: dependent drafts and heavy track-changes views confused writers; no branch-of-branch, timeline not showing branch relationships. — [Upwelling](https://www.inkandswitch.com/upwelling), [Entry 09](https://www.inkandswitch.com/patchwork/notebook/2024-version-control/09/)
- Embark: newcomers do not know what the views read; staleness; solo use. Potluck: non-programmers struggled with the formula language. — [Embark](https://www.inkandswitch.com/embark), [Potluck](https://www.inkandswitch.com/potluck)
- Local-first lists unsolved: version management beyond text, communicating who has which changes, permissions, history growth. — [Local-first](https://www.inkandswitch.com/essay/local-first)

### Inferences
- Wayfinding for newcomers is a recurring open problem across Embark, Muse and Patchwork. The lecture site's "veteran vs newcomer" aim is exactly where they report no solution.

### Gaps
- No Ink & Switch piece reports a study of zoom fatigue as such.

## Transitions between representations of one thing

### Takeaway
Their pattern is to keep one underlying record and let each representation read it, with structure added step by step ("gradual enrichment") and new marks visibly distinct from the original.

### Cited Findings
- Potluck: literal search, then pattern, named capture, computed column, slider, reusable timer; the text stays editable and the overlay is a distinct colour. — [Potluck](https://www.inkandswitch.com/potluck)
- Embark: the outline is the one data source for map, calendar and formulas. — [Embark](https://www.inkandswitch.com/embark)
- Inkbase: sketch first, add behaviour in the same place later. — [Inkbase](https://www.inkandswitch.com/inkbase)
- Malleable software: a gentle slope; several views over one dataset; levels as guardrails. — [Malleable](https://www.inkandswitch.com/essay/malleable-software)
- Patchwork: the same history, branching and timeline concepts carry across media, while the diff view is redesigned per medium. — [Entry 10](https://www.inkandswitch.com/patchwork/notebook/2024-version-control/10/)

### Inferences
- A lecture's recording, transcript, article, podcast and published version can be one record shown through five views, with a per-view way to display change (the Patchwork lesson that diffs are per domain).

### Gaps
- Nothing they wrote covers draft-to-published release specifically.

## What this means for the lectures site
Each is a mechanism to prototype; source in brackets.
1. **Always-possible return.** Every move between layers (list, lecture, source, card, canvas) has one reverse gesture that restores the exact place, scroll and filters. [Muse]
2. **Peek.** Opening a source from a card is a peek: it closes by itself when you release or press Escape, and stays only if you act inside it. [Muse]
3. **Depth haze.** The outer layer stays visible, dimmed more the farther away it is, and fades out as you approach; no layer is ever replaced by a blank page. [Muse]
4. **The shelf stays.** One strip carrying chosen cards through every page, summoned by a swipe or key, holding several items so you pick a subset. (The site's canvas and strip already do part of this.) [Muse, Capstone]
5. **Excerpt cards know their source.** A card carries its lecture address and time; arriving there highlights the exact words, and the back path takes as many steps as the way in. [Muse]
6. **No ceremony.** New card or note appears instantly with no name or format question; titles can come later. [Capstone, Muse]
7. **Answer under 100 ms.** Keep interface state in the browser, show the cached view first and fetch behind it; never put a spinner on a layer change. [Slow software, Local-first]
8. **Changes shown without a mode.** A "Show changes" switch on each lecture's article: additions lightly highlighted, deletions a small glyph with the old words on hover, one colour per author. [Upwelling, Entry 04]
9. **The minibar.** A thin strip at the top of an article or the path-to-publication page marking where changes fall, with chapter names above it, so a newcomer sees at once how it grew. [Entry 04]
10. **Since you were last here.** Remember each visitor's last visit per lecture and offer a compare against that point in the changes view; and a timeline of what was opened and when, grouped by date or by lecture. [Upwelling's stack compare, Account history]
11. **One plain sentence per change.** Each saved stage of an article gets a short summary line (written by Claude, edited by a person), shown on the timeline; merged work shows as one item. [Entry 09]
12. **Private first, offered when ready.** A draft stays private to its author until they offer it; on offering, the other person sees it with changes marked and chooses when to take it in. [Upwelling]
13. **Distinct voice for machine work.** Claude's text and cards keep a different look from the father's and Mendel's, and Claude's proposed edits arrive as a draft to accept in whole or part, with a rationale. [Inkbase, Entry 07]
14. **One record, many views.** Treat recording, transcript, article, podcast and published page as views of one lecture record; hover on any one highlights the matching place in the others (as Embark's outline and map). [Embark, Patchwork]
15. **Keep ways to find things.** Do not rely on the canvas alone: keep search, lists and an overview map, since the makers report getting lost; a saved "search card" that stays on the canvas is worth testing. [Metamuse 61, Muse]

For the donor screen: items 1-3, 7 and 9 are what can be felt in seconds (continuity, speed, a visible map of growth). For the other rabbi judging software: items 5, 8, 10 and 12 show care for sources, authorship and privacy. Note both audiences are my reading, not Ink & Switch's.
