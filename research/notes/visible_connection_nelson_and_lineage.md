# Visible connection: Ted Nelson and the lineage of ways to keep layers of information connected

**STATUS: complete draft, 2026-12-10 (resumed and finished by a second helper).** Basis tags: **[P]** = primary source fetched and read today (some fetches went through a summariser, so exact figures are as reported by it); **[2]** = secondary account fetched today; **[S]** = only a search result seen; **[M]** = my memory, unverified today. All text is paraphrase; quotations are under 15 words.

Audience note (addendum item 5): findings tagged **donor** bear on the first screen shown to the funder (production quality and use); tagged **rabbi** bear on the other rabbi judging it as software and service for his own recordings.

## 0. The short version
1. Nelson's "visible connection" is one idea in many bodies: side-by-side windows with lines (1965 onward), text that grows in place (stretchtext), pages that swing into position (XanaduSpace), and saved "setups" you move between with animation (ZX). He used motion, not only lines.
2. The strongest experimental evidence for transitions is narrow: animation helps people remember **where things are** (Bederson and Boltman: 0.4 vs 1.8 placement errors) and track objects (Heer and Robertson). It did not help recall of relationships, and review work warns that most "animation helps" results are confounded. So a transition earns its place when it moves the **same object** from the old view to the new one.
3. The oldest layered page in this archive's own world, the daf, is a designed answer to the same problem: fixed numbered pages, a centre and two margins, so a reader's eye can go text, Rashi, Tosafot and back.
4. Breadcrumb research says: location trails help, history trails are mostly redundant with Back. A trail that shows **the things themselves** is a direction mostly untried and untested.
5. The best working descendants (Wikipedia previews, Intermedia's local map, Pad++'s shrunken-child link, Sefaria's panel) all keep the origin on screen. The ones that tried everything at once (Xanadu's crossing lines) were judged unreadable.

## 1. What Nelson means by "visible connection" (findings so far)

### Cited findings
- Nelson's own summary page ("The Xanadu Parallel Universe", version xUniverse-D6, dated 15.10.16): an author should be able to
  show the exact connection between writings on different pages; the connection is as basic a unit of writing as "a paragraph or
  heading". His named examples of parallel documents with precise connections: the Talmud, legal commentary, Kinbote's commentary
  in Nabokov's *Pale Fire*. The web kept the link but dropped the visible bridge: its links are "jump-links" because you cannot
  see where you are going. [P] https://xanadu.com/xUniverse-D6
- Same page, his own list of demonstrations: 1972 mock-up (two windows with connection lines, from "As We Will Think", Online 72;
  a picture, not a working system); Pyxi (Ka-Ping Yee, 1999; two versions of the Declaration of Independence); CosmicBook (with
  Ian Heath, 2003; full-screen overlay so lines can cross windows); XanaduSpace (with Robert Adamson Smith, 2007; pages as slabs
  in 3D that move between positions on command, highlighted passages as solid "tetroids" joined by "beams", all "swooping and/or
  morphing" together); OpenXanadu (with Nicholas Levin, 2014; in the browser; sources scroll in side columns with bridges to a
  central article; shows only transclusion origins). [P] same URL
- "Xanalogical Structure, Needed Now More than Ever" (Nelson, ACM Computing Surveys 31(4es), 1999): transclusion = the same
  thing "knowably and visibly" in more than one place; links are not embedded, are two-way and can be applied by anyone;
  "transpointing windows" (visualisation first published 1965, term coined 1994) = connections drawn between side-by-side windows
  that stay attached to the content as windows scroll or move. He lists "Talmudic layout" among paper-era devices for
  connection, and "the parallelism of holy books". Figures use different marks for different relations: braided lines for
  transclusion, dotted for links, a stripe for a comment link, "origin beams" for where content came from.
  [P] https://webhome.cs.uvic.ca/~mstorey/teaching/infovis/articles/Xanalogical%20Structure.htm
- MIT forum video transcripts (undated on the pages): arrowheads follow the content when either window scrolls; an arrow may
  point at a whole paragraph or object, not just a point; "transvisibility" = seeing from one instance of a transcluded thing to
  another; "transparallel media" = things viewed together whose specific connections matter.
  [P] https://web.mit.edu/m-I-t/forums/hypertext/technologies/windows.htm ; https://web.mit.edu/m-i-t/forums/hypertext/technologies/finale.htm
- "Back to the Future: Hypertext the Way It Used To Be" (Nelson and Smith, dated 07.07.11, on XanaduSpace): documents are made
  of viewable units ("vunits") which need not be pages: text crawls, overlays, flying paragraphs, fountains of text. The current
  page sits on a "reading plane" / "line of fire" at screen centre; following a connection makes the page at its other end swing
  into place beside the current one as the "companion page"; pages not current stay in view. They admit two problems: readers
  get "lost in hyperspace", and visible connections become hard to follow as they multiply. [P] https://xanadu.net/XanaduSpace/btf.htm
- "As We Will Think" (Nelson, Online 72, 1972): reads Bush's trails as the core idea; describes the Parallel Textface (several
  documents on screen at once, links between them shown on request), stretchtext (text that stays on screen and grows a few
  words at a time), a moved passage that glows brighter so its limits in the new place can be seen, and insists on smooth,
  incremental text motion on the screen. [P] https://ia804706.us.archive.org/6/items/AsWeWillThinkbyTNx/AsWeWillThink%2CbyTNx_text.pdf
- *Literary Machines* ch. 2 (3rd ed., 1981): quote-windows (material shown from another document without copying, nestable, so a
  reader can step through layers to the original); "sameness-display" showing which parts of two versions match; the reader can
  ask what connects here from other documents, filtered by "sieving"; a stack of previous positions and a Return button.
  [P] https://cs.brown.edu/people/nmeyrowi/LiteraryMachinesChapter2.pdf
- Stretchtext: "Stretchtext, hypertext note #8", 29 April 1967; published 1970 in "No More Teachers' Dirty Looks" (Computer
  Decisions). Two throttles: one moves through the text, the other makes it longer or shorter in place. No links, no jump.
  [2] https://en.wikipedia.org/wiki/Stretchtext
- ZigZag (conceived 1981; Perl prototype by Andrew Pam 1996/97; GZigZag 2000 to 2003; US patent 6,262,736 of 2001, expired 2019):
  cells connected along any number of named dimensions, at most one neighbour each way per dimension; the screen shows two
  dimensions around a cursor cell and the user rotates a hidden dimension into view. [2] https://en.wikipedia.org/wiki/ZigZag_(software)
  McGuffin (2004): changing dimensions or cursor reveals, hides and rearranges nodes; H and I views; clones let one cell appear
  in several places; weaknesses: limited room, cells can be lost on rarely used dimensions. [2] https://profs.etsmtl.ca/mmcguffin/research/zigzag/
- Nelson's "ZX views" note (99.11.27): galleys (long text strips placed in 3D), beams between content, "work setups" = saved
  arrangements; moving between setups animates each galley's position, colour and brightness while galleys outside the set stay
  put; "peekaboo" views peel one dimension away and swing another in. [P] https://xanadu.com/zigzag/fw99/ZXviews.html
- 2021 interview: his core idea in his own words is parallel pages with visible connections; says "I consider myself a
  filmmaker"; calls documents that copy single-column paper an "imitation horse on a car". [2] https://www.notion.com/blog/ted-nelson
- Bush, "As We May Think" section 7 (1945): two items side by side, one key press joins them; trails are named and listed in a
  code book; an item can be on many trails; side trails; own comments inserted; a trail is replayed with a lever like turning
  pages, fast or slow; a trail can be copied and given to a friend who joins it into a wider trail.
  [P] https://www.w3.org/History/1945/vbush/vbush7.shtml
- Rosenberg, "Hummingbird Futures" (Cabinet 13, 2004) lists footnotes, marginalia and nested glosses "in the Talmud or medieval
  manuscripts" as hypertext precedents. [2] https://cabinetmagazine.org/issues/13/rosenberg.php
- The archived Xanadu "parallel examples" page (98.11.29) does NOT mention the Talmud: its examples are the Bible in its
  versions, Rashomon, Hamlet's versions, the Bill of Rights, Pale Fire, variant lists of saints, the Three Mile Island phone
  transcripts. [P] https://gwern.net/doc/www/www.aus.xanadu.com/a231d70c821f6c43c430b6195f2068d0594e910e.html

### Added in the second session: Nelson, further points
- *Dream Machines* excerpt: stretchtext described as a second throttle that opens gaps between phrases and fills them, text stored as a stream with extra material coded to "altitudes"; related forms: hypergrams (branching pictures), hypermaps that add detail as magnification rises, queriable illustrations. The excerpt I could read does NOT discuss parallel text, visible connection by name, or the Talmud. [P, partial excerpt] https://faculty.washington.edu/farkas/TC510-Fall2011/NelsonDreamMachinesExcerptFromNMRsite%20-%20Copy.pdf
- Where the Talmud shows up in Nelson's own words: the 15.10.16 summary page and the 1999 paper (section 1 above). I did not find it in *Computer Lib/Dream Machines*; treat any claim that he built his idea on the Talmud as resting on those two later texts only.
- A hostile reading: Gwern, after seeing Xanadu run at the 50th anniversary of *Computer Lib*, judged the side-by-side crossing-lines demo unreadable and range transclusion "a solution in search of a problem"; he prefers vertical, layered navigation (popups, abstracts, collapsible sections, backlinks) with named anchors instead of byte ranges. [2] https://gwern.net/xanadu
- Nelson and Smith themselves concede two problems: readers get lost, and visible connections become hard to follow as they multiply (section 1, "Back to the Future"). That concession is the design constraint for every mechanism below.
- Appleton's survey of Xanadu patterns: hover previews and link unfurls only half-deliver "visible links" because they preview a destination, not the exact connected text; parallel documents survive as tabs and sidebars showing about two documents; transpointing windows survive in niche tools (LiquidText, a Roam demo). [2] https://www.maggieappleton.com/xanadu-patterns

## 2. Mechanism: the saved, named trail (Bush, 1945, and what came after)
- **What.** Bush's trail is a first-class object: named, listed, replayable at speed, copyable to a friend who splices it into theirs (section 1). [P]
- **Problem it solves.** Association is how people think, but a path through material is lost the moment you leave it. A saved trail makes the route reusable and shareable.
- **Descendants.** Textnet's paths as a default tour (Conklin's survey), Hyperties tracking the reader's path, the Symbolics Document Examiner's bookmarks. [P] https://www.ics.uci.edu/~andre/informatics223s2017/conklin.pdf
- **Trigg and Zellweger.** Trigg's NoteCards guided tours and tabletops (CSCW 1988; a guided tour is an author's path, a tabletop a spatial gathering of cards) [S] https://dblp.uni-trier.de/rec/conf/cscw/Trigg88.html. Zellweger's scripted documents: a path is a list of steps, each a place in a document, an action (open a window, play a voice note) and a timing; played automatically or at the reader's pace. She names the cost: the reader gets only routes the author prepared. [P] https://xeroxparcarchive.computerhistory.org/indigo/voice/ptz/scripteddocs/ScriptedDocs.tioga!2
- **Why it faded.** The web gave history to the browser's Back button and trails to nobody; saved shareable paths survived mainly as playlists and slide decks.
- **Today.** A trail is an ordered list of (lecture, moment, action) steps stored as a record; "play the trail" scrolls and highlights each, reader-paced by default, auto-paced as a choice. Fits the existing canvas and the lecture-to-publication path. Both audiences: **donor** (a guided tour of the archive) and **rabbi** (his own teaching order over recordings).

## 3. Mechanism: views and level clipping that travel with a link (Engelbart's NLS)
- **What.** NLS "view specifications" let the user choose how a file shows: clip to a number of levels, show only the first line of each statement, filter by content. A link could carry a view with it, and a jump could name the view to land in. [P] https://web.stanford.edu/class/history34q/readings/Engelbart/Engelbart_AugmentWorkshop.html
- **Problem.** Arriving somewhere in full detail loses the plot; arriving in the right level of detail keeps it.
- **Why it faded.** It needed commands and a keyset; the mass web had one view.
- **Today.** A link into a lecture that also says "land in outline view" or "land on the paragraph, collapsed to headings"; the canvas dial (nothing, boxes, titles, contents) is already a view spec, and a link could set it.

## 4. Mechanism: stretchtext and fluid links (connection in place)
- **Stretchtext** (Nelson, 1967; published 1970): the text on screen grows or shrinks with no jump; the reader keeps the whole page. [2] https://en.wikipedia.org/wiki/Stretchtext ; [P] section 1.
- **Fluid links and fluid documents** (Zellweger, Chang, Mackinlay, Hypertext 1998; CHI 2000): the gloss opens between the lines, surrounding text reflows around it, and the move is animated so the reader sees where the gloss came from. The page I fetched had only bibliographic data, so what I know of the mechanism rests on the earlier report and the title ("informed and incremental link transitions"). [S] https://homepages.cwi.nl/~media/bridge/entries/ht98:zellweger.html and https://dblp.uni-trier.de/rec/conf/chi/ZellwegerRMC00.html. I could not read the paper's study results: **gap**.
- **Intermedia's version** (Brown, late 1980s): following a link highlights the destination block, so the eye lands on the right passage; the aim stated was that a reader can follow a link without losing the original place. [P] https://www.microsoft.com/en-us/research/uploads/prod/1988/01/The-Concept-and-the-Construction-of-a-Seamless-Information-Environment.pdf
- **Today.** Details/summary with animated height, the CSS anchor and popover APIs, and `startViewTransition` make the in-place gloss cheap. Wikipedia's hover cards are the mass-market form of "see the destination without leaving" (section 9).

## 5. Mechanism: the beam, parallel pages and companion pages
- **Transpointing windows / parallel documents with bridges** (Nelson; section 1): lines that stay attached to content as windows scroll. Variations: one mark per relation (braided = transclusion, dotted = link, stripe = comment), "origin beams" showing where a quoted thing came from, arrows that point at whole paragraphs.
- **XanaduSpace "companion page":** following a connection swings the far page in beside the current one on a "line of fire"; non-current pages remain in view. [P] https://xanadu.net/XanaduSpace/btf.htm
- **Evidence of limits.** Nelson and Smith: connections get hard to follow as they multiply. Gwern: crossing lines unreadable. Appleton: parallel windows show about two documents in practice and fail on phones. [P/2 as above]
- **Intermedia's answer:** show only the links of the active "web" (a layer of links laid over unchanged documents), so each person's or each purpose's connections do not clutter. [P, Intermedia paper]
- **Pad++'s answer:** a followed link opens the target beside the current item, shrunk, so the parent-child relation is visible; one gesture returns to the parent. [P] https://www.cs.umd.edu/projects/hcil/jazz/learn/papers/uist-94-pad.pdf
- **Today.** One connection drawn at a time (the one under the cursor or the one you just followed), not all at once; many faint, one strong. Layers of links as selectable "webs" map neatly onto this site: sources, concept links, stories, ideas, each toggleable.

## 6. Mechanism: guarded disorientation, what "lost in hyperspace" research found helps
- **Conklin (1987):** the two problems are disorientation and cognitive overhead. Aids reported: graph browsers (Intermedia's global and local maps), history and backtrack (Hyperties), bookmarks, guided tours, typed links, and speed: KMS held frame changes to about half a second; tree structures cut the load because moves are parent, sibling or child. He treats a window-per-node as secondary to a browser. He does not discuss landmarks or fisheye views. [P] https://www.ics.uci.edu/~andre/informatics223s2017/conklin.pdf
- **Landow's rhetoric of departure and arrival:** only a thin secondary page was readable (it frames the reader as a traveller, sorts concerns into navigation, departure and arrival, and says overviews help orientation; some rules about clearly marked anchors are called debatable). The substance of the rhetoric is unverified here. [2, thin] https://www2.iath.virginia.edu/elab/hfl0100.html
- **Bernstein's *Patterns of Hypertext* (1998):** names recurring shapes: Cycle (return to an earlier node and leave by a new route), Counterpoint (two interleaved voices), Mirrorworld (a parallel thread that echoes the main one), Tangle (links with few cues, which invites disorientation), Sieve, Montage (several writing spaces on screen reinforcing each other), Neighborhood, Split/Join, Missing Link, Navigational Feint (an option visible but not meant to be taken yet, showing the scope of the work). [P] https://eastgate.com/patterns/Print.html
- **Inference.** Counterpoint and Mirrorworld describe what a lecture beside its source or its article already is; the Feint is a ready name for showing the donor how much more there is without making him go.

## 7. Mechanism: focus plus context, fisheye and zoom
- **Furnas, generalized fisheye views (1986):** each item gets interest = its importance minus its distance from the focus; show those above a threshold. Trees keep the ancestor line to the root, then siblings, then cousins. Examples: a calendar showing today by hour, this week by day, the rest coarser; a program view with the edited line plus enclosing structure. A reported test (20 people, a botanical taxonomy, deciding which of two places comes first) gave 52% with two flat views, 64% with fisheye plus flat and 75% with two fisheye views; I read this through a summariser and have not checked the table, so verify before quoting. [P, summariser] https://pages.cpsc.ucalgary.ca/%7Esaul/581/exer.eps/4furnas86.pdf
- **Pad and Pad++ (Perlin and Fox 1993; Bederson and Hollan 1994):** semantic zooming: an object redraws itself by its on-screen size (a calendar shows a year label small, months larger); distant jumps zoom out to show both ends, then in. [P, Pad++] link above. Perlin and Fox, Raskin, Seadragon and Prezi: [M], unverified today.
- **Cone trees (Robertson, Mackinlay, Card 1991):** selecting a node turns the tree about one second so the node and its ancestors face you; the authors claim animation hands the "work out what moved" to perception, offloading seconds to tens of seconds of re-understanding, but from demonstration and use, not a formal study. [P] https://cs.brown.edu/courses/cs237/2000/1999/cone.pdf
- **Also [M]:** Spence and Apperley's bifocal display (1982), the perspective wall, document lens, Table Lens, hyperbolic browser. Not re-read.
- **Today.** The "lecture opened inside the index" or "paragraph focus with the rest of the lecture as outline" are fisheye on a tree; the canvas dial is a global semantic zoom.

## 8. Evidence on animation: when a transition preserves the plot and when it decorates
| Study | What was tested | Result | Condition that mattered |
|---|---|---|---|
| Bederson and Boltman, UMD CS-TR-3964 | 20 people, Pad++ family trees, each link jump animated 1 s with slow-in slow-out vs instant; [P] https://www.cs.umd.edu/projects/hcil/jazz/learn/papers/CS-TR-3964.pdf | Rebuilding the layout from memory: 0.4 vs 1.8 errors (weighted 0.4 vs 3.35), 37.8 s vs 50.9 s. No difference in navigation time, recall of relationships, or satisfaction; about a quarter said it slowed them. | Benefit was large when the instant condition came first, small when animation came first (order effect). Flat map, no overview, one fixed duration. Paper credits object constancy. |
| Heer and Robertson, InfoVis 2007 | 24 adults, chart-to-chart transitions, 1.25 s (experiment 1) and 2 s (experiment 2) | Animation beat static for tracking (all p<.001) and for estimating change in 3 of 4 chart types (not stacked bars). Staging beat direct animation for zoom/filter and scatter timestep; heavy multi-stage sequences raised error. Preferred: staged > direct > static. | About 1 s per stage; avoid rescaling axes or keep gridlines as landmarks; group changes that move together; simple translations over rotations. [P] https://homes.cs.washington.edu/~jheer/files/2007-AnimatedTrans-InfoVis.pdf |
| Tversky, Morrison, Betrancourt, IJHCS 2002 | review of animated vs static graphics | Many pro-animation results had extra content or interactivity in the animated condition; well-controlled studies often found no advantage. | Helps with learner control (pause, replay, step), and for fine continuous change or reorientation. Principles: congruence (the motion should match the thing explained) and apprehension (it must be perceivable: slow, simple). [P] https://hci.stanford.edu/courses/cs448b/papers/Tversky_AnimationFacilitate_IJHCS02.pdf |
| Chevalier, Dragicevic, Franconeri, TVCG 2014 | staggered animation and visual tracking | The title says the effect of staggering was "not-so-staggering"; I could not read the results page. [S] https://www.cs.toronto.edu/~fanny/animations/index.html | **gap**: do not claim numbers. |

- **Reading the table.** Animation helped where the task was to know *where something went* (spatial memory, tracking), not to understand what it means. Two limits: it helps most when the viewer had no other cue (the order effect), and more staging is not better.
- **Rule of thumb for builders** (inference): animate only the **same object moving or growing** from the old view to the new, 0.5 to 1 s, eased, interruptible, with something unchanged left on screen as a landmark; skip animation that merely reveals new content.
- **Donor / rabbi.** The donor sees the transition once and feels production quality; the rabbi uses it forty times and the 25% who found it slow are him. Make speed a setting and honour reduced-motion.

## 9. Mechanism: see-through layers
- **Magic Lenses / Toolglass (Bier, Stone, Pier, Buxton, DeRose, 1993):** a sheet between the work and the cursor with a region and an operation (magnify, wireframe, recolour). Only the region changes; the surrounding drawing stays, so context is never lost; lenses stack; moving the sheet away exits the mode and no permanent space is used. [P] https://www.billbuxton.com/tgml93.html
- **Transparent layered interfaces (Harrison, Ishii, Vicente, Buxton, CHI 1995):** 16 students, Stroop-style task. Interference with the layer behind was no worse than baseline at 5% foreground transparency, appeared at 10%, grew and levelled around 50%. Reading the back layer was poor at 5% (about 15% errors) and good from about 20% up. So focused and divided attention pull in opposite directions; 10 to 20% and up is a workable range, and outlines around text helped legibility. [P] https://www.interruptions.net/literature/Harrison-CHI95-p317-harrison.html
- **Why it matters for the canvas.** The canvas over the page is a see-through layer. These numbers say: if the canvas is to be read **with** the page, give its text a solid or outlined backing (divided attention); if it is to be ignored while reading, keep it under about 5 to 10% visible. A dial, as he has, is the right control.
- **Tufte's layering and separation, and cartographic layers:** [M], unverified today.

## 10. Mechanism: spatial hypertext (the canvas's ancestors)
- Systems: Aquanet, NoteCards, gIBIS, VIKI (Marshall and Shipman), later VKB. People skipped explicit links and expressed relations by **placement, proximity, colour and border**. VIKI's spatial parser recognises lists, stacks, composites and lets users convert informal arrangements into explicit links. [P] https://people.engr.tamu.edu/shipman/spatialhypertext.html
- **Lessons stated there:** location is a memory aid; **constructive ambiguity** (near but not quite) lets people hold unsure relations; visual language evolves with understanding; shared spatial spaces need less up-front agreement than link structures; groups tend to add more visual structure as they grow; converting between spatial and link structure is hard. Aquanet's predefined node and relation types made changing structure mid-task difficult.
- **For this site.** Cards that nest should not force type choices at creation; offer "this looks like a list/stack, make it one" afterwards. Piles and "incremental formalization" were not in the page I read (the term is Shipman and Marshall's, [M]; the page does not use it): **gap**.

## 11. Mechanism: the printed page as a layered thing
- **The daf.** Bomberg (a Christian printer in Venice, 1519-23, with Jewish staff) set Gemara centre, Rashi in the inner margin, Tosafot in the outer, and fixed numbered pages so a passage could be cited exactly; almost every later edition kept this layout and pagination. [2] https://blog.nli.org.il/en/daf_gemara/ . (The page does not mention Vilna; the 1880s Vilna edition is [M].)
- **As hypertext.** Porush reads the daf as hypertext: marginal notations as "hot buttons", commentaries as frames read at different speeds, a symposium without a single authority. [2, an essay, not a study] https://www.technorhetoric.net/3.1/coverweb/porush/contra4.html . Rosenberg likewise lists glosses and marginalia as precedent (section 1). Nelson lists "Talmudic layout" himself (section 1).
- **What is designed.** (a) One address system (folio and side) that every layer shares; (b) a fixed place for each layer, so the eye learns where to look; (c) the layers differ in size and typeface, so hierarchy is felt before it is read. [My inference from the layout facts; Bomberg's design intent is not documented in what I read.]
- **Footnotes.** Grafton (via a review): the note's job is evidence, letting a reader check a claim against a source; medieval and classical margins carried explanation and allegory more than citation; notes later moved from endnotes to the foot of the page. [2] https://www.lrb.co.uk/v20/n06/frank-kermode/enemy-of-the-enemies-of-truth . Glossa Ordinaria, ordinatio, Parkes, the Rouses, de Hamel, Tufte's sidenotes: **not read today [M]**. Gwern calls the Tufte-CSS sidenote approach broken and superseded in his setting. [P] https://gwern.net/design-graveyard
- **Today.** The lecture page as daf: the transcript is the centre, quoted sources the margin, and each carries the same address (lecture, paragraph or minute) so every layer can cite every other. The site already does the Sefaria side; the missing part is the shared address shown on the page (paragraph numbers or minutes in the margin).

## 12. Mechanism: previews, backlinks and stacks today
- **Wikipedia page previews, 2016 A/B:** pageviews per session unchanged (2.88 vs 2.88), about 0.34 cards seen per pageview, 7.9% of previews clicked through, link interactions longer than 1 s up about 42%, switched off in about 0.02% of sessions; Firefox only, instrumentation problems acknowledged, time on page not measured. So previews let people look without leaving, did not cost browsing, and were rarely refused. [P] https://www.mediawiki.org/wiki/Page_Previews/2016_A/B_Tests
- **Gwern:** has built about seven popup systems; screenshot thumbnails were dropped as too much work for too little; he prefers layered vertical navigation to side-by-side. [P/2] https://gwern.net/design-graveyard ; https://gwern.net/xanadu
- **Sefaria:** clicking a passage opens a Resource Panel with related texts grouped by kind (commentary, Tanakh, Mishnah...); "Open" puts one beside the text being read. The help page does not say how a reader returns. [P] https://help.sefaria.org/hc/en-us/articles/18613227644316-How-to-Find-Interconnected-Texts
- **Matuschak's stacked notes:** each page opens to the right and the earlier ones fold to narrow spines; the Obsidian "Andy Matuschak mode" is the copy. I could only get forum threads, not Matuschak's own explanation, so what makers report about orientation is **not verified** here. [S] https://forum.obsidian.md/t/sliding-panes-andy-matushcak-mode-plugin/7652/54
- **Roam, Obsidian, Logseq, Notion synced blocks, Are.na, Arc peek, iOS peek:** not researched in this pass: **gap**. Appleton's summary covers them in passing (section 1 additions).

## 13. Mechanism: breadcrumbs, three kinds
- **Location** (where this page sits in the hierarchy): NN/g's recommendation; helps people arriving from search or a deep link and jump up; small cost, little confusion, harmless if ignored; does not fix a muddled structure. **Path** (history): NN/g calls it largely useless, since Back exists, people loop, and it does nothing for people who land deep. **Attribute** (the chosen filters): useful only where there is no hierarchy, e.g. product filters. NN/g's note: the article is from 2007 and a newer guideline exists that I did not read. [P] https://nngroup.com/articles/breadcrumb-navigation-useful
- **Contrary evidence for path trails** is in the hypertext literature: Hyperties' path tracking and Conklin's backtracking were judged helpful where the web had no good Back (1980s hypertext). [P, Conklin]
- **Trails of the things themselves** (thumbnails of the actual paragraph or card, not their names) were not found tested anywhere in what I read: **gap**, and an opening for a prototype. Bush's trail, Matuschak's spines and the canvas card are closest.
- **For a lecture archive.** Where a reader may be at a lecture, a paragraph, a source, a story, an idea, the location trail can be an honest one: the hierarchy is shallow but the thing's kind and address vary. Use location for "where", and the **attribute** form for the filtered views (topic + text + speaker).

## 14. Directions not taken that deserve a prototype
1. **Stretchtext on a transcript.** One slider: headings only, summaries, full text, full text with sources. Never a jump.
2. **Companion page swing.** Following a source makes the source slide in beside the paragraph on a visible line, then follow the audio.
3. **Trail as a first-class, shareable object** (Bush; Zellweger scripts) with auto and reader-paced playback.
4. **Link carries a view** (Engelbart): a link says which dial level to arrive in.
5. **Webs as togglable layers of links** (Intermedia): sources, concepts, stories, ideas as separate switchable layers over the same transcript.
6. **A breadcrumb of the things themselves**: a row of tiny cards (the paragraph you left, the source you opened), each returns you exactly.
7. **Constructive ambiguity** (VIKI): a card on the canvas can be "near but not tied", and a formalise-later action turns a pile into a list or a link.
8. **Scripted tours with timing** (Zellweger) for the donor: a self-playing walk through one lecture's path to publication.

## 15. What this means for the lectures site
Each item: the mechanism, then the evidence it rests on.
1. **Move the same object, not a new scene, between views.** The lecture card becomes the lecture header; the quoted words become the source's highlighted passage. 0.5 to 1 s, eased, interruptible, with reduced-motion honoured. Evidence: section 8 (Bederson and Boltman placement errors 0.4 vs 1.8; Heer and Robertson tracking; Tversky review on confounds).
2. **Leave a landmark unchanged during every transition** (the menu, the player bar, the section's colour). Heer and Robertson advise landmarks when scales change; Conklin's half-second KMS frames.
3. **Never stage in more than two steps.** Heer and Robertson: heavy sequences raised errors.
4. **Make speed and motion a visible setting.** About a quarter in Bederson and Boltman felt slowed. Pairs with the rabbi audience.
5. **Show one connection strongly, the rest faintly.** Nelson and Smith's own admission about multiplying connections; Gwern's verdict on crossing lines (section 0 additions, 5).
6. **A hover or tap preview on every link into a lecture or source, plus a keyboard route.** Wikipedia: rarely disabled, no loss in browsing, more dwell. (The site already has `peek.js`; this confirms the direction.)
7. **A shared address on every layer** (paragraph numbers or minutes in the margin), as the daf's folio does. Section 11.
8. **Location breadcrumb always; path trail only as cards.** NN/g on location vs path; gap on trails of things.
9. **Webs as layers (Intermedia)**: a switch per kind of connection on the lecture page. Section 5.
10. **Backing for canvas text over a page.** Transparency numbers: below about 5% the layer behind is unreadable and above about 10% it intrudes; a solid or outlined card backing resolves the divided attention problem. Section 9.
11. **Level of detail travels with the link**: a link sets the canvas dial. Engelbart, section 3.
12. **A fisheye lecture view**: the paragraph in focus in full, nearby paragraphs as lines, distant ones as chapter titles. Furnas (figures to be verified), section 7.
13. **Open a followed source beside the origin, shrunk, with one gesture back** (Pad++). Section 5.
14. **Name the trail and let it be sent.** Bush, Zellweger. Section 2. For the donor, the "tour" button; for the rabbi, "my order of these recordings".
15. **Pile first, formalise later** on the canvas; no required card types (Aquanet's lesson). Section 10.

**Which strands bear on the two audiences.** *Donor:* 1, 2, 14 and the scripted tour in section 14.8 (a thing that plays and impresses in under a minute). *Rabbi judging it as software for his own recordings:* 4, 6, 7, 9, 11, 15 (speed, control, shared addresses, trust that nothing is lost).

## 16. What I could not reach or check
- Landow's rhetoric of departure and arrival (only a thin secondary page); Chevalier et al.'s numbers; the Fluid Links paper's own results; Matuschak's own account; Roam, Obsidian, Logseq, Notion, Are.na, Arc peek; Perlin and Fox, Raskin, Seadragon, Prezi, bifocal, perspective wall, hyperbolic browser, document lens, Table Lens (all memory only); HyperCard's visual effects, FRESS, Storyspace, NoteCards' own papers (memory only); Glossa Ordinaria, Parkes, Rouse, de Hamel, Tufte on layering and sidenotes (memory only); Nelson's *Literary Machines* beyond chapter 2.
- The Furnas accuracy figures came through a summariser and should be checked against the paper before quoting.
- No pages were looked at in the browser this session.
