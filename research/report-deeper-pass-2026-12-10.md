# Keep the words still while layers open

*Deeper pass for the design lab (`lab/design/`), 10 December 2026. It builds on the morning's quick report,
`notes/reports/Layers, transitions and living structure.md`, and stands on its own. The notes behind it are in
`notes/research_notes/Layers and living structure deeper pass/` (twelve strands, plus a `data/` folder with the measurements).*

The best layered websites do not keep their layers connected by motion. They keep them connected by stillness. In this pass six
well-regarded sites were driven in a browser and watched frame by frame, and eleven had their code read. Not one grew a card into
the page it opened, and no page-transition rules were found in the code of eleven sites. Linear's changelog has the feature wired in
and switches the default whole-page fade off.
What the good ones do instead is plain and testable: the source opens beside the words while the words stay where they were; an
item opens as a layer over its list, so the list never goes away; every state has its own address; and Back returns to the exact
pixel. The sites that fail lose your place: a footnote that throws the reader 20,000 pixels down a page, a phone that comes back
935 pixels off, pop-ups stacked on pop-ups. Christopher Alexander's *The Nature of Order* says the same thing in his own terms. Keep
the large centres still, let the new place grow out of something already there, and never take a step that destroys the whole.
Research on animation agrees but sets a limit: motion helps people remember where things went (0.4 against 1.8 placement errors)
and does not help them understand. So motion earns its place only when the same object moves from one view to the next. On colour,
Alexander's own colour plates were measured, 120 of them, along with the first screens of fourteen award winners. The two differ in
kind. His pictures sit on mid-tone, varied, mostly warm grounds of about half the area, with a second field of about a quarter and a
strong colour on about a tenth. The winners sit on flat white or black grounds of about 80 percent, with a pinpoint accent. Judged by
his eleven colour properties, the winners' median is 11 of 22, and the lab's Bound and Volume palettes already score 17. For this
archive the lesson is to win where archive sites lose points (usability, accessibility, never losing the reader's place) and to make
its one unique claim visible at once: no other archive found shows the sources a teacher quotes beside the moment he speaks them.
The rules at the end turn all of this into checks a person or a headless browser can run.

## What this pass measured, and how far to trust it

The morning report rested on award listings and makers' write-ups. Its author could not open the winning sites or measure a colour.
This pass could. A headless browser (Chromium driven by a script, with no screen) took screenshots of fourteen award-winning sites at
1440 by 900 pixels, and the colours were counted and judged against Alexander's eleven colour properties
([per-site records](../research_notes/Layers%20and%20living%20structure%20deeper%20pass/data/web/colour_judged.json)). Six sites were
driven through a real journey at desktop and phone widths, recording what persisted, what moved, how long it took and where Back
landed. Eleven sites had every transition time and easing curve in their style sheets counted. All 2,243 pages of the four Alexander
volumes were scanned for colour, and 146 pictures on 101 pages were measured
([plates](../research_notes/Layers%20and%20living%20structure%20deeper%20pass/data/plates/measured.json)). Books 1 and 2 were read for
still pages and for process, Books 3 and 4 for colour. Separate strands covered Ted Nelson and the older lineage, Ink & Switch, the best
collaborative software, archives of recorded teaching, and the craft and platform of 2026.

Three limits matter. First, everything on the web was seen in a headless browser through a proxy, so waits are longer than at home,
and nothing was seen on the family's own phones. Second, the colour verdicts are one rater's judgement, checked against numbers, with
no second rater. Third, the plates are scans of printed photographs: the order and proportion of areas survive reproduction, exact
hues and chroma do not. Book 2 is also about how a thing is made, not how a visitor moves through it, so reading it as a grammar for
transitions is an analogy. It is a close one, and the places where it is ours and not his are marked.

## Award-winning layered sites win by keeping your place, not by motion

The layered winners from 2021 to 2026 share three things: one element that carries you between layers, an address for every item,
and a choice between a guided way through and a dense one. The Book of HOV (Webby 2024, Cultural Institutions) is this archive's
closest relative: **its audio player doubles as chapter navigation, the narration keeps playing while you browse, and full transcripts
sit beside it** ([Linked by Air](https://www.linkedbyair.net/work/146-the-book-of-hov)). Oculi Mundi offers **two modes over the same
content, Explore and Research, with the mode kept in the address**, so a link keeps it ([Q42](https://q42.nl/en/work/oculimundi)).
Ottografie won Webby's Best Navigation/Structure in 2026, a category judged on information architecture alone, with **one interface
element that stays on screen everywhere and changes its job** from navigation to zoom tool to hint
([Awwwards](https://www.awwwards.com/ottografie-reinvented.html)). The Rijksmuseum's Stories layer **sits over any page so the reader
never leaves it** ([Q42](https://q42.nl/en/work/rijks-website1)). The Pentagram Archive won Best User Experience in 2026 as a plain
archive: an address for every one of its 2,000 projects, a first-visit welcome card of about 60 words with one button, and search by
colour, shape and concept that it calls AI
([Webby](https://winners.webbyawards.com/2026/websites-and-mobile-sites/features-design/best-user-experience/363516/pentagram-archive)).
Mouthful of Dust claims WCAG 2.2 AA (the web's accessibility standard), offers Manual and Cinema modes and reduced motion, and **was
open-sourced so other institutions can reuse it**, the nearest precedent for software other rabbis might adopt
([Good Design](https://good-design.org/projects/mouthful-of-dust/)).

Watching six sites move confirmed the pattern and overturned one of the morning's claims. **None of the six carried the connection by
motion.** None grew a thumbnail into its item, morphed a title, or cross-faded the whole page. The code of eleven sites' home and
inner pages held **no View Transitions rules** (the browser feature that animates from one page to the next). The one place they turned
up was Linear's changelog, watched separately, and there the style sheet deliberately turns off the default whole-page fade so that
only named parts may move. The connection was carried by three still devices instead.
On Sefaria, tapping a verse opens its commentary beside it while **the verse, tinted, stays exactly where it was**, and each panel
state is an address (`?with=Commentary`, then `?with=Rashi`), so each Back undoes one step. On Are.na, an item opens as a layer over
its channel, which stays mounted underneath at the same scroll, and **the item lists every other channel it lives in, with a preview
on hover**. On Ink & Switch's essays, 19 side notes sit in a 200-pixel margin level with their words, never a click away. Motion, where
present, was short and small: 50 to 500 ms, mostly 125 to 400 ms, on opacity. The worst case was a footnote on The Public Domain
Review: the reader pressed it at 1,427 pixels and Back left him at 21,403, among the endnotes, his paragraph gone
([watched-transition notes](../research_notes/Layers%20and%20living%20structure%20deeper%20pass/watched_layer_transitions.md)).

Research on failure says the same. **59% of benchmarked sites break at least one expectation of the Back button; 37% mishandle
overlays, which people expect Back to close; 27% mishandle filters**, and broken Back caused people to abandon sites in testing
([Baymard](https://baymard.com/blog/back-button-expectations)). **13% send people back to the top of a list after they view an item**,
and people then stop opening items at all ([Baymard](https://baymard.com/blog/return-same-place)). Stacked overlays leave people unsure
whether dismissing closes one layer or all of them ([NN/g](https://www.nngroup.com/articles/accidental-overlay-dismissal/)), and
scroll-jacking (a page taking over the scroll wheel) disorients most people, worst where text must be read
([NN/g](https://www.nngroup.com/articles/scrolljacking-101/)). Juries notice. Awwwards weighs design 40, usability 30, creativity 20,
content 10 ([Awwwards](https://awwwards.com/about-evaluation)). Its two archive-type Sites of the Day in November 2026 both scored
lowest on usability, **7.09 and 7.16**, and the first had accessibility as its weakest developer score
([Creative Reference Library](https://www.awwwards.com/sites/creative-reference-library);
[197 Historias](https://www.awwwards.com/sites/197-historias-ilustradas)). That is where a layered archive has room to win.

| What winners do | What layered sites that lose do |
|---|---|
| Open the deeper thing beside or over the one you came from, which stays visible | Replace the page, or send you to the bottom of it |
| Give every layer state its own address; Back undoes exactly one step | Let Back skip several layers or close everything |
| Restore scroll to the pixel, with the same query and filters | Return to the top of a list, or 935 px off on a phone |
| Keep one instrument fixed across layers (a player, a search bar) | Bring new menus and furniture with every layer |
| Show "where else this lives" inside the item | Hide relations behind a jump you cannot preview |
| Offer two depths of one content (Explore and Research) | Force one depth on newcomer and regular alike |
| Keep motion short, small and optional, or leave it out | Decorate, make you wait, or hijack the scroll |
| Treat accessibility as part of the design | Score 9 for animation and 6 for accessibility ([ZURB](https://radar.zurb.com/article/your-award-winning-site-might-be-locking-people-out)) |

## Visible connection: what Nelson asked for, and what the evidence lets us keep

Ted Nelson's complaint is that web links are "jump-links": you cannot see where you are going. His answer, from 1965 on, was parallel
documents with visible bridges between them, and he named **the Talmud, legal commentary and Nabokov's *Pale Fire*** as examples
([Nelson, 2016](https://xanadu.com/xUniverse-D6)); his 1999 paper lists "Talmudic layout" among paper-era devices for connection
([ACM Computing Surveys](https://webhome.cs.uvic.ca/~mstorey/teaching/infovis/articles/Xanalogical%20Structure.htm)). He also worked
with motion: in XanaduSpace, following a connection swings the far page into place beside the current one, and pages not current stay
in view. And he admitted the two costs himself: **readers get lost, and visible connections become hard to follow as they multiply**
([Nelson and Smith](https://xanadu.net/XanaduSpace/btf.htm)). A critic who saw Xanadu run judged its crossing lines unreadable
([Gwern](https://gwern.net/xanadu)). So the design constraint is: draw one connection strongly, the one being followed, and the rest
faintly or not at all.

The evidence on animation is narrow and clear. In a controlled study, **animated one-second link jumps cut errors in rebuilding a
layout from memory from 1.8 to 0.4**, yet made no difference to navigation time or to recalling relationships, and about a quarter of
people said it slowed them ([Bederson and Boltman](https://www.cs.umd.edu/projects/hcil/jazz/learn/papers/CS-TR-3964.pdf)). Animated
chart transitions helped people track objects, staging helped up to a point, and heavy multi-stage sequences raised errors
([Heer and Robertson](https://homes.cs.washington.edu/~jheer/files/2007-AnimatedTrans-InfoVis.pdf)). A review found that many
pro-animation results had extra content in the animated condition, and that well-controlled studies often found no advantage
([Tversky and others](https://hci.stanford.edu/courses/cs448b/papers/Tversky_AnimationFacilitate_IJHCS02.pdf)). The rule that follows:
animate only **the same object moving or growing** from the old view to the new, leave an unchanged landmark on screen, never stage in
more than two steps, and make speed a setting, because the rabbi who uses it forty times a day is the quarter who felt slowed.

Breadcrumbs come in three kinds. **Location** crumbs (where this sits) help people who arrive from search or a deep link; **path**
crumbs (your history) are largely useless because Back exists; **attribute** crumbs (the filters you chose) help where there is no
hierarchy ([NN/g](https://nngroup.com/articles/breadcrumb-navigation-useful)). A trail made of **the things themselves**, tiny cards of
the paragraph you left and the source you opened, was found tested nowhere. It is an opening, and it fills the one gap Sefaria's own
help pages leave: they document no way back.

The oldest layered page in this archive's world is a designed answer to the same problem. Bomberg's Venice Talmud of 1519 to 1523 set
Gemara in the centre, Rashi in the inner margin and Tosafot in the outer, on fixed numbered pages that every later edition kept
([National Library of Israel](https://blog.nli.org.il/en/daf_gemara/)). Three things in it are design, and all three transfer: one
address system shared by every layer, a fixed place for each layer so the eye learns where to look, and layers that differ in size and
face so hierarchy is felt before it is read. The site already links Sefaria; what is missing is the shared address shown on the page,
paragraph numbers or minutes in the margin.

Several older directions were not taken by the web and deserve a prototype here. **Stretchtext** (Nelson, 1967): one control that makes
a transcript grow from headings to summaries to full text to full text with sources, never jumping
([Wikipedia](https://en.wikipedia.org/wiki/Stretchtext)). **The named, replayable, shareable trail** (Vannevar Bush, 1945): a path through
material saved as an object, played at the reader's pace, handed to a friend
([Bush](https://www.w3.org/History/1945/vbush/vbush7.shtml)); Polle Zellweger's scripted documents added timing and named the cost, that
the reader gets only the author's routes ([PARC](https://xeroxparcarchive.computerhistory.org/indigo/voice/ptz/scripteddocs/ScriptedDocs.tioga!2)).
**A link that carries its view** (Engelbart's NLS): arrive collapsed to headings, or on one paragraph
([Stanford](https://web.stanford.edu/class/history34q/readings/Engelbart/Engelbart_AugmentWorkshop.html)); the canvas dial is already a
view setting, and a link could set it. **Webs of links as switchable layers** (Intermedia): sources, concepts, stories and ideas each
toggled over the same transcript
([Intermedia](https://www.microsoft.com/en-us/research/uploads/prod/1988/01/The-Concept-and-the-Construction-of-a-Seamless-Information-Environment.pdf)).
**The shrunken child** (Pad++): a followed link opens beside the current item, smaller, with one gesture back
([Pad++](https://www.cs.umd.edu/projects/hcil/jazz/learn/papers/uist-94-pad.pdf)). **Constructive ambiguity** (VIKI): on a spatial canvas,
people express relations by placement and nearness, and should be able to turn a pile into a list later rather than declare types first
([Shipman](https://people.engr.tamu.edu/shipman/spatialhypertext.html)). **Fisheye views** (Furnas, 1986): the paragraph in focus in
full, nearby ones as lines, distant ones as chapter titles ([Furnas](https://pages.cpsc.ucalgary.ca/%7Esaul/581/exer.eps/4furnas86.pdf)).
Among award entries, **Bear 71** laid a linear narrated life over a landscape you roam freely, which is "the lecture plays while you
wander its sources" ([Comm Arts](https://www.commarts.com/project/22862/bear-71)); the 2013 Rijksmuseum site offered only two doors and
was called a "second museum" ([Dutch Design Awards](https://www.dutchdesignawards.nl/en/gallery/rijksmuseum-website/)); Warlives built
each life as a timeline pointing to its sources, the pattern for a concept-map entry ([EHRI](https://ehri-project.eu/node/1239)).

The canvas over the page is a see-through layer, and there are numbers for that. In a study of transparent layers, **reading the back
layer was poor at 5% foreground opacity (about 15% errors) and good from about 20%; interference with the front task appeared at 10%
and grew to about 50%** ([Harrison and others, CHI 1995](https://www.interruptions.net/literature/Harrison-CHI95-p317-harrison.html)).
So a canvas meant to be read with the page needs solid or outlined backing behind its text, and a canvas meant to be ignored while
reading should be faint. The dial the canvas already has is the right control.

## Alexander: still pages, transitions, and what use may change

Book 1's fifteen properties are a checklist for a screen at rest, and several carry numbers. **Levels of scale:** centres come at
sizes with definite jumps, about 2 to 1 or 3 to 1 at each step; a single jump of about 20 to 1 is too big, and something under a tenth
of a centre's size is unlikely to help it (Book 1, pp. 147 to 149). The common web failure is both extremes: a full-width hero then
16-pixel text, or five font sizes 14, 15, 16, 17 and 18, which he would call Albers, not levels. **Boundaries** must be "of the same
order of magnitude" as what they bound and made of centres themselves (p. 159), so a one-pixel hairline round a 600-pixel panel is not
a boundary, and a margin of sources, times and notes is. **Good shape** is compact, an outline between about 1:1 and 1:2, rarely 1:4
(p. 183). **The void** is one quiet field at the heart of the main centre with the detail at its edges, not emptiness spread round the
margins (pp. 222 to 225). **Roughness** comes from real content meeting a regular order, such as a long Hebrew title taking two lines,
never from fake grain or wobble (pp. 210 to 217). His matrix of how the properties depend on one another (p. 238) makes **contrast,
positive space and not-separateness** the most depended-on, so a screen that fails those is dragged down on the rest: fix them first.

Two warnings stop the checklist turning mechanical. A property can be formally present with nothing happening (note 9, p. 242), so the
checklist is necessary and never sufficient. And the final judge is his comparison of feeling: which of two things is the better picture
of your whole self (pp. 316 to 320). His Julian Street Inn tiles show why it must be slow: everyone first preferred the tidy version,
and only repeated back-and-forth found the better one (pp. 362 to 363). Function is not separate from this. A control that is hard to
hit is a dead centre (Book 1, chapter 11).

Book 2 describes how life is made, step by step, and reads closely as a grammar for screens that change while someone watches.
**Keep the large centres still**: the larger the centre, the less it should change (Book 2, pp. 22, 45 to 48). **Let the new place grow
out of a latent centre of the old**: nothing wholly new is injected; newness comes from strengthening what is there (pp. 53 to 54).
**Every intermediate stage is itself a whole**: the pigeon's wing changes utterly between beats and nothing is abrupt (p. 27).
**One destroying step ruins a sequence** and is very hard to recover from (pp. 61 to 63). **Motion designed as a picture in advance**
is the image-driven building he rejects, the mailbox set on a little pyramid (pp. 58, 129 to 132). One correction to the morning report:
Alexander says larger wholes come first "typically, though not always" (p. 218). Matisse began with the space of the head and its
boundary, then the main lines, then detail (pp. 242 to 244); but a small thing pressed may lead and the whole form round it, like a
plant in a forest. So "large to small" is his usual order, not his rule. He says nothing about going back; that Back must restore the
previous whole intact is our inference from his rule that pruning leaves the larger centres intact (p. 65).

He also says how use can shape a place without wrecking it. A small path to the beach becomes the favourite route and then governs
where the next houses go (p. 122); a carpenter's shop after decades has every tool in the right place (p. 102). The guard that keeps a
site predictable for a regular comes from the same pages: **use may grow and strengthen small and middle centres; it never moves the
large ones.** A lecture used often may gain weight where it is; it does not jump to the top of the menu. And tools are never neutral: a
kitchen planner that can make a monstrosity as easily as something good is not a living process, while a sequence that walks a person
through the centres in order is (pp. 504 to 505). That is the case for a canvas that helps a person make a main card, a boundary of
related cards and space between, rather than one that only allows any arrangement of boxes. Read for the two first-screen audiences, a
donor sees "production value" in a dense field of real, working centres and an archive already partly unfolded, each lecture at its
stage; the rabbi sees it in controls that work like a good chisel and a sequence that never forces him back a step (p. 306).

## Colour: his plates and the award winners measure as different kinds of thing

Alexander gives eleven colour properties (Book 4, p. 173): hierarchy of colours, colours create light together, contrast of dark and
light, mutual embedding, boundaries and hairlines, sequence of linked colour pairs, families of colour, colour variation, intensity and
clarity of each colour, subdued brilliance, and colour depends on geometry. He names the first, **a clear hierarchy of unequal areas**,
as the strongest cause of inner light and failing it as "the single most common mistake" (pp. 175, 178). His own counts run from Inca
feathers at 70, 25, 5 to a Persian miniature in eight steps down to 1 percent. He insists the black-and-white version of a pattern must
itself be beautiful (pp. 187 to 191), and **ends the colour chapter on three black-and-white photographs captioned "pure inner light"**.
In Book 3 he finds a building's colour on the building itself: paper studies always come out different "because the areas and
intensities are so different", so he mixes on site, the large fields first and the smallest amounts last, and replaces real white with
the palest green because white was too dazzling (Book 3, pp. 616 to 622).

Measuring 120 of his plates turns that into ranges. Colour here is written in OKLCH: L is lightness from 0 (black) to 1 (white), C is
chroma, how colourful (0 is grey; a strong screen red is about 0.25), and h is hue as an angle. **The largest area takes a median of 50%
(34 to 77% for the middle eight in ten), the second about 25%, and each step down is a little under 2 to 1. Mid-tone grounds are 64% of
the plates, dark 19%, light 17%; a white ground appears in 2 of 120. Mean chroma is about 0.065, and the strongest colour has chroma
about 0.13 on about a tenth of the picture.** The ground is warm or near-neutral in 106 of 120, and blue is most often the small partner
of a warm field. No praised ground is flat ([plates notes](../research_notes/Layers%20and%20living%20structure%20deeper%20pass/alexander_colour_plates_measured.md)).

The fourteen winners measure differently in kind. Their largest field is about 80% at the median, their second field 2 to 15%, **no
winner has a mid-tone ground, pure white or pure black covers more than half the screen on six of them, every interface ground is
perfectly flat, and accents are as strong as his (C 0.17 to 0.25) but cover 0.2 to 1.3% of the screen**, a tenth of his share. Scored 2
for each property present and 1 for each partly present, out of 22, **the winners' median is 11** (the notes first said 9.5; the
fourteen scores are 3, 6, 6, 8, 9, 9, 10, 12, 12, 13, 14, 16, 16, 18). The common properties among them are colour on the structure,
clarity of the accent, families and dark-light contrast; the rare ones are boundaries and hairlines (none fully present), linked pairs
and mutual embedding (one each), and hierarchy (two)
([award-winner colour notes](../research_notes/Layers%20and%20living%20structure%20deeper%20pass/colour_in_award_winners.md)).

| Site (award) | Score of 22 | What it does with colour |
|---|---|---|
| Nordiska museet ([Webby 2025](https://winners.webbyawards.com/2025/websites-and-mobile-sites/general-desktop-mobile-sites/cultural-institutions/324196/nordiska-museet)) | 18 | Aubergine ground with vermilion, a close warm pair, vermilion carried into both fields; holds in greyscale. Departs from him: the large field is the deep one |
| Rijksmuseum ([EDA 2025](https://awards.europeandesign.org/winner/261930)) | 16 | Quiet slate and warm greys echoing the paintings; one orange on the ticket button; the paintings supply the variation |
| Spotify Web Player (Webby 2024) | 16 | The only winner whose areas step like his tables (53, 10, 10, 8, 7, 7); red taken from the album art, a small green play button as its partner |
| Lando Norris (Awwwards Site of the Year 2025) | 14 | Every neutral leans toward the lime's hue: the clearest "family" in the set |
| Oculi Mundi ([EDA 2024](https://awards.europeandesign.org/winner/260409)) | 13 | Engraved-paper ground with ink lines running through it; old map colours glowing on a globe |
| Book of HOV ([Webby 2024](https://winners.webbyawards.com/2024/websites-and-mobile-sites/general-desktop-mobile-sites/cultural-institutions/289534/the-book-of-hov)) | 12 | Full-strength ultramarine over 88% of inner screens: the reverse of subdued brilliance |
| Google Fonts ([Webby 2024](https://winners.webbyawards.com/2024/websites-and-mobile-sites/features-design/best-user-interface/280800/google-fonts-redesign)) | 9 | 92% near-white, a stock blue at 1%; redeemed by blue-leaning greys and blue only on the active control |
| Pentagram Archive ([Webby 2026](https://winners.webbyawards.com/2026/websites-and-mobile-sites/features-design/best-user-experience/363516/pentagram-archive)) | 8 | 70% pure black, no interface colour; all colour is in the projects |
| Dropbox Brand (Webby 2025) | 6 | 96% pure white with a full-chroma blue: no dark-light pattern at all |
| The Pudding ([ONA 2023](https://awards.journalists.org/entries/the-puddings-portfolio/), a journalism award) | 6 | White with red, green and blue blocks of equal weight: his "crude primaries" and "equal areas" failures together |
| *Stripe Press (no award confirmed)* | 19 | Each book page takes its palette from a painting and steps it like a plate; tones too narrow |
| *Lab: Volume, Bound* | 17 | Navy and paper with gold; strong on pairs, dark-light, embedding |
| *Lab: Martinez (made after the notes were written, see below)* | 17 | A mid-tone red earth ground on half the screen, a primrose sheet, straw margins, a small deep blue band: his usual scheme |
| *Lab: Lapis, Wool, Tallit, Paper (today)* | 15, 13, 10, 6 | Lapis is the only palette on his usual scheme (warm field, blue on 11%); Paper looks and scores like the white-ground winners |

Two things lift a winner's score more than anything: a real second colour field, not just a ground and a button, and real material
(paintings, maps, album art) supplying the colour and the variation. Awards are not judged on colour, so a winner shows what juries
tolerate in colour, not what they reward. On Alexander's measure, the lab's better palettes are already ahead of most winners.

The medium sets one hard limit that neither side mentions. **For text to reach a 7:1 contrast ratio (the level for long reading), no
neutral ground between about L 0.47 and 0.67 works with any text colour.** That band is where his grounds most often sit (median L
0.57). The way through also follows his hierarchy: let the mid-tone or deep colour be the frame, the menu, the player and the bands,
and put long reading on a light sheet. The notes disagree on how big that sheet should be. The plates suggest the sheet be the second
field, about a quarter of the screen; the colour notes and the sites built for reading put the reading surface as the largest field. My
reconciliation: on a first screen or an index, the frame can lead (about half) with the sheet second; on a reading page the sheet leads,
but at about 45 to 60% rather than the web's 85 to 95%, with a real second field of 20 to 35% around it. Alexander's Bihbahan page is
the model: pale written panels about 40%, warm browns about a third, a small deep blue sky and a black thread (Book 4, p. 221).

Four choices remain for the owner, because his plates and the winners point different ways. The **size of the ground** (his 50 to 75%
against the web's 80%), **mid-tone grounds** (most of his plates, no winner), **the strength of the large field** (Nordiska and HOV win
with a saturated field; he wants it subdued at about chroma 0.065), and **warm or blue** (his fields are mostly warm with blue as the
small partner; Bound and the web are blue with a warm accent). Inverting Bound to a warm cloth with a small blue would follow his
plates; keeping it follows the web and the tallit idea.

**The lab has since tried that inversion.** After the notes for this report were written, the builder of the lab's colour page made a
seventh palette, Martinez, from Alexander's own Martinez house and its floor (Book 3, pp. 593 and 619): a mid-tone red earth ground, a
primrose sheet to read on, straw margins, a deep blue band and a straw gold thread. Measured on the lab's front door its fields are
50, 23, 11, 10 and 6 percent, inside the plates' ranges, and by the same rater's rules it scores 17 of 22. It is now the lab's default
so that the owner meets it first. Two cautions: it has not been judged in place by the slow comparison Alexander asks for, and its
large field is a plain colour with a soft fall of light, not real material, so the rule against flat large fields is still unmet.

## For two people rarely online together, the past matters more than the present

Gutwin and Greenberg split what collaborators need to know into the present (who is here, what they are doing, where) and the past
(what happened, who did it, how it got here), and they name the cheapest source of awareness: **feedthrough**, what objects give off
when they are changed, at no cost to the person changing them
([Gutwin and Greenberg](https://www.cs.usask.ca/faculty/gutwin/1999/WA-theory/Theory-submitted-TR.html)). Tam and Greenberg list what
someone coming back needs: who changed what, when and in what order, how, and why, which systems rarely capture except through a note;
they cite earlier software where **users could not tell whether anything had changed since their last visit**
([Tam and Greenberg](https://cspages.ucalgary.ca/~tam/research/2006/ChangeAwareness-IJHCS06.pdf)). For a father and son who are hardly
ever online at the same moment, that is the brief: presence history and the history of each card are the live features; live cursors
are a luxury. Erickson and Kellogg's "social translucence" adds a reason for restraint: show enough that people are accountable, not
so much that they feel watched ([CACM](https://cacm.acm.org/research/social-translucence)).

Ink & Switch supply the mechanisms. Upwelling found that **writers dislike being watched mid-draft** and copy text elsewhere or go
offline to avoid it; its answer is private drafts offered when ready, each with a title, accepted or declined whole
([Upwelling](https://www.inkandswitch.com/upwelling)). Its change display keeps insertions lightly shaded and deletions as a small mark
with the old words on hover, because heavily edited text in track-changes style was hard to read. In their Patchwork notebook, the
favourite summary of a long document's history was a **minibar**, a thin strip showing where changes fall with section names above,
and **AI-written one-line summaries of each edit were the most useful way they found to grasp how writing changed**
([entry 04](https://www.inkandswitch.com/patchwork/notebook/2024-version-control/04/);
[entry 09](https://www.inkandswitch.com/patchwork/notebook/2024-version-control/09/)). Muse removed "opening" a board: you zoom toward
it, farther boards sit under a darker haze, and **the same gesture always takes you back**; looking into a source is a "peek" that
returns by itself unless you act there ([Muse](https://www.inkandswitch.com/muse)). Its makers also report the cost: people get lost on
an infinite canvas, need search and a map, and were confused when undo stopped after moving between boards
([Metamuse 61](https://museapp.com/podcast/61-listener-questions-2)). So the canvas must never be the only way to find a lecture.

The best collaborative tools add three habits. **A comment is a mark on the content that is also a row in a list**, and each leads to
the other: Frame.io's card and timeline bubble, SoundCloud's comment at a moment on the waveform
([Frame.io](https://help.frame.io/en/articles/9105251-commenting-on-your-media)). **Anchors are stored more than one way**: Hypothesis keeps
a position, a character offset and the quoted words with about 32 characters either side, and re-finds a note by trying them in turn;
it first hid notes it could not re-find, which made them seem to vanish, and now shows them in an Orphans tab
([Hypothesis](https://web.hypothes.is/blog/fuzzy-anchoring/); [Orphans](https://web.hypothes.is/blog/showing-orphaned-annotations)).
**Following is opt-in**: Figma tried making "follow the presenter" mandatory, found it felt wrong, and made it a click on an avatar
that you can leave at any time ([Figma](https://www.figma.com/blog/multiplayer-editing-in-figma/)). On conflicts, makers chose simple
rules: Figma lets the last writer win per property of each object, so two people touching different things never collide. For a site
that saves whole records, the honest minimum is never to overwrite silently, to keep both versions, and to merge by card rather than
by whole canvas.

Speed decides how all this feels. Ink & Switch's measurements put the threshold for a noticed delay at about **100 ms for an action**,
with dragging noticed far sooner ([Slow software](https://www.inkandswitch.com/slow-software)). A static site cannot match their
local-first tools, but it can keep interface state in the browser, show the cached view first, prerender the likely next page, and
never put a spinner on a change of layer.

## Modern and native to the AI age, without looking AI-made

Anthropic's own account of generic AI design names the cause, "distributional convergence", sampling from the middle of what a model
has seen, and the result: Inter, purple gradients on white, little motion
([Claude blog](https://claude.com/blog/improving-frontend-design-through-skills)). A reading of its later skill names a **second wave of
defaults: a warm cream ground near #F4F1EA with a high-contrast serif and a terracotta accent; a near-black ground with one acid-green or
vermilion accent; and a broadsheet layout with hairline rules and no rounded corners**
([dev.to](https://dev.to/kenimo49/anthropic-rewrote-frontend-design-skill-3-ai-design-cliches-named-with-hex-codes-22m4)). The site's live
Warm paper ground, #F6F4EF with Source Serif, sits within a hair of the first. The lab's daf layout with hairline rules risks the third.
Neither is wrong for a Talmud-shaped archive, but each must look chosen: a palette taken from real material, a specific Hebrew face, and
a signature element nobody else has, the thread from spoken words to their source.

Serious designers locate "AI-native" in behaviour, not look. Karri Saarinen of Linear calls chat "a very weak and generic form" and
argues for a functional application with ordinary interface where AI functions sit like tools on a carpenter's workbench
([Linear](https://linear.app/blog/design-for-the-ai-age)). In "Output isn't design" he warns that products that look polished at first
glance unravel in use, and grounds this in **Christopher Alexander's *Notes on the Synthesis of Form***
([Linear](https://linear.app/blog/output-isn-t-design)): the most respected product designer in this pass reaches for the same author the
site's owner does. NotebookLM's **inline citations open the supporting passage itself**, not a whole document
([Google](https://blog.google/technology/ai/notebooklm-goes-global-support-for-websites-slides-fact-check/)). The AI features that juries
have actually rewarded are **search by meaning**: Pentagram's search by colour, shape and concept, and the Rijksmuseum's Visual Search,
which finds works like the one you clicked. Amelia Wattenberger argues for text shown at several levels at once, the focused paragraph
in full and the story around it as summaries, with AI generating the levels and the interface gluing them together
([Wattenberger](https://wattenberger.com/thoughts/fish-eye)). Descript makes the transcript the editing surface and keeps cuts visible
rather than erased ([Descript](https://help.descript.com/getting-started/edit-like-a-doc)). Snipd's lesson is a warning: its capture
gesture took over the 15-second skip-back that people use far more often
([Latent Space](https://latent.space/reading/snipd-podcast-learning/)). For this archive, AI-native means every chapter, index entry,
idea, story and cleaned paragraph Claude made opens its proof in one press, the exact words highlighted and the audio cued, and Claude's
work keeps a distinct look from the father's and the son's, as Ink & Switch's Inkbase gave machine-made marks their own "computer voice"
([Inkbase](https://www.inkandswitch.com/inkbase)).

The archives field confirms the opening. The settled pattern for audio tied to text is a transcript tab and an index tab beside the
player and one search across both, with a hit count per layer, as Yale's Fortunoff viewer does
([Fortunoff](https://fortunoff.library.yale.edu/research/search-the-archive/aviary-use-tips/)); podcast apps add each word lit as it is
spoken ([Apple](https://www.apple.com/newsroom/2024/03/apple-introduces-transcripts-for-apple-podcasts/)). Sermon software sells volume,
"20+ pieces" from one sermon ([Pulpit AI](https://subsplash.com/pulpit-ai)), not understanding. **No archive read in this pass ties a
speaker's quoted sources to the moment of speech.** That is this site's own claim, for both audiences.

The web platform has just caught up with a static site of separate pages. **As of 8 December 2026 every major browser engine ships
cross-document View Transitions: Chrome and Edge from 126, Safari from 18.2, Firefox from 162**, according to MDN's compatibility data;
caniuse still marks Firefox partial ([caniuse](https://caniuse.com/cross-document-view-transitions)). Two lines of CSS let named
elements carry over from one page to the next, and browsers without it change pages as before. A navigation slower than four seconds
skips the transition ([Chrome](https://developer.chrome.com/docs/web-platform/view-transitions/cross-document)). Prerendering on hover
(Speculation Rules) is Chrome and Edge only, and is what makes a transition feel instant
([Chrome](https://developer.chrome.com/blog/speculation-rules-improvements)). The design guides agree on numbers: most interface motion
100 to 300 ms, a change of place 250 to 400 ms, nothing routine past 500 ms, ease-out for things entering, nothing animated for actions
done hundreds of times a day, everything interruptible and honouring reduced motion
([NN/g](https://www.nngroup.com/articles/animation-duration/); [Kowalski](https://emilkowal.ski/ui/great-animations);
[Vercel](https://github.com/vercel-labs/web-interface-guidelines)). Keeping audio playing across full page loads is not possible without
rewriting the site as a single-page app; the honest route is to restore the position, name the player bar so it appears to stay put,
and offer a desktop Picture-in-Picture player in Chrome and Firefox.

## The rules, each with a test

These turn the findings into checks. "Headless test" means a script in a headless browser can run it; "eye test" means a person must
look, at real size, on the real device.

### First screen

| Rule | Test | Rests on |
|---|---|---|
| One page with two depths: a showcase mode for the donor and a dense research mode for a rabbi or a regular, the mode kept in the address and remembered | Open `?mode=research` in a new tab: same mode | Oculi Mundi, Mouthful of Dust |
| Lead with a teaching, not a tool: a lecture playing with its quoted source beside the very words, and its index, article and path to publication in view | Eye test: no screenshot of software controls is the first thing seen | Fortunoff, Letterform, Sacks against Pulpit AI |
| One claim that opens its proof in one press: an idea or index entry that opens the paragraph with the words highlighted and the audio cued, then returns | Press, Back: same screen, same pixel | NotebookLM; Bederson and Boltman |
| Scale in one plain sentence, each count paired with a thing someone did ("64 lectures, n hours, n sources traced; this month, ...") | Eye test: no dashboard tiles | Letterform; National Archives' own caveat |
| At most one welcome card, under about 60 words, one button and Skip, shown once per browser | Second visit shows no card | Pentagram Archive, 197 Historias |
| Nothing pops up over the first screen: no banner, notice or helper box | Headless test: no element above the main content on load | Sefaria's stacked pop-ups |
| Only timed lectures in the showcase (the lit word must follow the voice) | Every showcased lecture has word times | Apple Podcasts transcripts |
| For the rabbi: a real finished lecture of this archive, then "add yours", with what comes out of one recording and the statement that his recordings stay private | Eye test | Perusall study's call for worked examples; the sermon-software gap |
| A quiet Support line in the site's own voice, never on a lecture page | Eye test | Public Domain Review, Sacks |
| The archive shown as a whole already partly unfolded: each lecture at its station on the path to publication | Eye test: covering any one lecture leaves the whole still pointing to its place | Alexander, Book 2, pp. 252 to 255 |

### Flow between layers

| Rule | Test | Rests on |
|---|---|---|
| A quoted source opens beside its words; the words never move | The paragraph's top changes by 0 px when the source opens | Sefaria, Ink & Switch |
| Never send a note or source to the bottom of a page | No anchor jump of more than one screen for a note | Public Domain Review's 20,000 px loss |
| Every layer state has an address; Back undoes exactly one step | n clicks in, n Backs out, identical screenshots | Sefaria `?with=`, Baymard |
| Back restores scroll to within 10 px at 1440 and 412 px | Headless test at both widths | Rijksmuseum's phone failure |
| Back to All lectures shows the same card under the pointer, with the same filters and view | Headless test | Baymard: 13% fail and people stop opening items |
| One overlay at a time; each has a visible ×; Back closes it | Nothing can open on top of the reading window | NN/g overlays |
| One instrument stays fixed across layers: the player bar (and the step bar) in the same place on every lecture page | Same position before and after; named for View Transitions | Book of HOV, Ottografie, Rijksmuseum's search bar |
| Every item lists where else it lives, with a preview on hover ("this idea in other lectures") | Hover shows the passage without navigating | Are.na |
| A small labelled way up at the top left of every deeper layer ("‹ All lectures") plus a location breadcrumb; history only as a trail of the things themselves | Eye test | Linear, Rijksmuseum; NN/g breadcrumbs |
| Keep the large centres still: menu, frame and main column change least | Screenshot diff: only the inner region changes | Alexander, Book 2, pp. 22, 45 to 48 |
| No frame where the old has gone and the new has not come: show a skeleton where the layer will sit, never a blank slate | Frame capture: no blank frame | Alexander, Book 2, p. 27; Are.na against Rijksmuseum |
| Press feedback within 100 ms on every card and source word | Frame capture | Ink & Switch latency; Sefaria's tint |
| Motion only for the same object carried over (title, step bar, player), 300 to 400 ms deeper with a decelerating curve, reverse on Back; no whole-page fade | Root fade off; one named element moves | Linear; Material container transform; Bederson and Boltman |
| Steps of one lecture (Listen, Article, Audio, Publish) slide about 20 to 30 px along one axis in about 250 ms; unrelated sections fade in 150 to 250 ms | Direction reverses on Back | Material shared axis and fade through |
| Nothing done many times a session animates: play, seek, speed, filter, next paragraph | Response under 100 ms | Kowalski, Rauno Freiberg, Carbon |
| Nothing past 500 ms; every transition interruptible; motion off under reduced motion; speed a setting | Reduced-motion run shows no movement | NN/g; Bederson and Boltman's slowed quarter |
| Prerender lecture and editing links on hover (moderate eagerness) | Chrome DevTools shows prerendered; expired Access sign-in does not break it (untested) | Speculation Rules |
| Audio: restore the position, name the player bar, offer Picture-in-Picture on desktop | Back to a lecture resumes at the same second | Platform notes |

### Shared canvas

| Rule | Test | Rests on |
|---|---|---|
| "Since you were here" line per person on every canvas and lecture, opening to what changed | Change a card as one person; the other sees it named and dated | Tam and Greenberg; Dourish and Bellotti |
| New since your last visit is marked on the thing itself | Mark appears only on changed cards | Feedthrough |
| Three states for anything written: mine, offered (with a title), shared; the other takes it or leaves it whole | No machine merge of text | Upwelling |
| Merge by card, never by whole canvas; on a conflict keep both and ask once | Two edits to two cards both survive | Figma; Hypothesis on silent loss |
| Store each anchor three ways: lecture time, paragraph and a short quote with context; show anything that cannot be re-found under "moved" | Re-cut a transcript; no card vanishes | Hypothesis |
| A titled history with a one-line summary per save (Claude may draft it), a minibar of where changes fall, and replay of how the canvas grew | Eye test | Patchwork entries 04 and 09 |
| Following is a read-only view of the other person's last save, opt-in; no live cursors | Eye test | Figma; Upwelling's fishbowl |
| Canvas text read with the page has solid or outlined backing; a canvas meant to be ignored stays faint | Contrast of canvas text over page ≥ 4.5:1 | Harrison and others |
| Depth shown by a haze on outer layers; opening a source from a card is a peek that returns unless you act | Eye test | Muse |
| No ceremony: a card appears at once with no name or type question; piles can be turned into lists later | One press makes a card | Capstone, Muse, VIKI |
| Keep search, lists and indexes; never make the canvas the only way to find a lecture | Every lecture reachable without the canvas | Metamuse 61 |
| The canvas helps make centres (a main card, a boundary of related cards, space between), and use grows small centres but never moves the menu | Eye test | Alexander, Book 2, pp. 102, 122, 504 to 505 |
| Machine-made cards and text keep a distinct look from the father's and the son's | Eye test | Inkbase |

### Still pages

| Rule | Test | Rests on |
|---|---|---|
| Fix positive space, contrast and not-separateness first | Colour every empty region on a screenshot: each compact (about 1:1 to 1:2) and convex; major zones differ decisively in lightness; something crosses each zone's edge | Alexander, Book 1, p. 238 |
| Levels of scale in steps of about 2 to 3 (up to 5), none over 10, no runs of near-equal sizes | Measure a chain: window, column, panel, heading, line, letter | Book 1, pp. 147 to 149 |
| The sources margin is the boundary: about a third to a quarter of the text column's width, made of real units (sources, times, notes) | Measure; check it is not empty gutter | Book 1, pp. 159 to 162; the daf |
| A shared address on every layer: paragraph numbers or minutes in the margin | Every layer cites the same address | The daf; Nelson |
| One quiet field at the heart of the main centre (the paragraph being read), detail at its edges | Largest empty region sits at the focus, not at the margins | Book 1, pp. 222 to 225 |
| Roughness only from content: no ellipsis to keep a grid, no fake grain | Search the CSS for truncation and noise overlays | Book 1, pp. 210 to 217 |
| One family of proportions, radii and angles; two-ness (text and commentary) repeated at each scale | List the radii and ratios used: a few related values | Book 1, pp. 218 to 221 |
| Reading column 34 to 41 em; body 17 to 20 px at line height 1.5 to 1.65; heading steps 1.25 to 1.4 with one display step; one serif for reading, one sans for the interface | Computed styles | Measured on Linear, Public Domain Review, Stripe Press, iA |
| One search over every layer of a lecture (words, chapters, sources, index entries) with a count per layer | Eye test | Fortunoff |
| Every AI-made thing opens its proof in one press | Click each kind | NotebookLM; Saarinen |
| Check against the named AI defaults: if the ground is within a few units of #F4F1EA with a serif display and a warm accent, or the layout is hairline-ruled broadsheet, change at least one axis on purpose and write down why | Compare tokens | The frontend-design skill's three clichés |
| Choose between versions by the slow comparison: both at real size with real content, back and forth many times, a one-second glance as well as a long look, two or three people, first inclination recorded apart from final choice | Record both choices | Book 1, pp. 316 to 365 |
| WCAG 2.2 AA, keyboard use, captions and transcripts | Automated check plus keyboard walk | Mouthful of Dust; Awwwards accessibility scores |

### Colour

| Rule | Test (on a 1440 by 900 and a 412 px screenshot) | Rests on |
|---|---|---|
| Decide the light and dark pattern first; it must be good in greyscale | Lightness from 5th to 95th percentile spans at least 0.36; two largest fields differ by L 0.3 or more | Book 4, pp. 186 to 192; 9 in 10 plates; Nordiska |
| A real hierarchy of areas on frame screens: largest 35 to 75%, second 12 to 37%, each further step about half, at least four areas of 2% or more | Cluster the screenshot | Book 4, pp. 174 to 178; 120 plates |
| Give middle tones real area through a frame, rail, band or step bar | At least 20% of the screen between L 0.45 and 0.72 | Plates' median 46% mid |
| Read on a sheet, frame with a ground: body text only on surfaces of L 0.80 or above (or 0.30 or below) | Every paragraph's surface lightness | The contrast limit at L 0.47 to 0.67 |
| No pure white or black in large areas; the sheet below L 0.97 with a trace of hue | No #FFFFFF or #000000 field over 5% | Book 3, p. 622; better-scoring winners |
| Whole-screen mean chroma 0.04 to 0.08 | Area-weighted mean | Plates' median 0.065 |
| One strong colour as a field of about a tenth (a band or bar) at chroma about 0.13, with its most brilliant point under 2% and on the thing that matters now (the playing moment, the current source) | Strongest colour's share and where it sits | Plates; Lapis; Spotify's play button |
| Strong colours are fills, rules and marks, not text | No body text in the thread colour | Plates notes |
| Every neutral leans toward the main hue (within about 25 degrees); section colours share lightness, chroma and undertone | Hue of each near-neutral | Book 4, pp. 206 to 210; Lando Norris |
| A boundary between two fields is a third colour whose lightness differs from both; in his plates it is usually lighter or brighter than both | Sample across each boundary | Book 4, pp. 201 to 206; Ushak, Gawhar Shad |
| Carry each main colour into the other field in small amounts | Small marks of A inside B and of B inside A | Book 4, pp. 192 to 195; Nordiska |
| No flat large fields: variation from real material (page scans, cloth, photographs), never a repeating CSS weave | Largest area splits into two or more clusters; no periodic pattern | Book 4, pp. 210 to 215; Bound's weave measured flat |
| Warm field with a cool partner by default, unless the owner chooses the web's blue-with-gold | Hue of ground and strongest colour | 106 of 120 plates |
| Judge every palette in place, on real pages, phone by day and laptop by night, never as swatches; then write the values down once as tokens | Eye test; one token file | Book 3, pp. 616 to 622 |

## What this pass corrects in the morning report

| The morning report said | The deeper notes say |
|---|---|
| Winners make "the thing you pressed become the place you arrive" and use motion to say what changed | None of six watched sites carried the connection by motion, and the code of eleven sites held no View Transitions rules. They rely on still devices: beside, over, exact Back. Moving the same object is supported by research, but it would put the site ahead of the sample, not in line with it |
| Order transitions "from large to small" | That is Alexander's usual order, "typically, though not always"; a small thing pressed may lead (Book 2, p. 218) |
| A survey reports winners use muted grounds, one saturated accent and no pure black or white | Measured: six of fourteen winners have pure white or black over half the screen; grounds are about 80%, flat, never mid-tone; median 11 of 22 on Alexander's colour properties |
| Bound is the recommended palette | Bound scores 17, above every winner, but inverts his plates (blue field, warm accent), its sheet is close to lamp white (L 0.973), its weave measures as flat as a plain fill, and on the old first screen it was a two-step page (77% and 14%). Lapis and Wool are closer in structure; none has a mid-tone ground or real variation |
| Cross-document View Transitions: Firefox partial, about 90% of browsers | MDN gives full support from Firefox 162, released 8 December 2026; caniuse still marks it partial |
| Pentagram Archive could not be opened | Seen: every item has an address, a first visit gets one short card; the award's entrant is AREA 17 and Pentagram |
| Nelson's own example of a parallel document is the Talmud page | True of his 2016 summary and his 1999 paper; not found in *Computer Lib* or his 1998 list of examples |
| Fluid links part the text; Matuschak's notes stack as spines | Neither was confirmed from a primary source in this pass; treat as descriptions, not tested findings |
| Muse has "a way back that never fails" | Within a board, yes; its makers also report people getting lost on the infinite canvas, needing search and a map, and confusion when undo stopped between boards |
| Colour in winners could not be measured | Now measured for fourteen winners, the plates and the lab's palettes (six when the notes were written, seven with Martinez) |

## Conclusion

The question the owner asked was how to move between layers without wiping the slate clean. The surprise of this pass is that the
answer is mostly not motion. The sites that keep people oriented do it by never taking the first thing away: the verse stays while its
commentary opens, the list stays under the item, the reader lands on the same pixel. That is Alexander's rule for a living process
stated for a screen: keep the large centres, grow the new from what is there, and take no step that destroys the whole. Motion is a
second, optional layer on top, worth it only where one named thing carries over, and the platform now allows exactly that at no cost.
Because the watched winners do not yet do it, a restrained version here would be ahead of the field rather than following it, and it
should be judged by the slow comparison Alexander describes, not by how it looks in a one-minute demo.

The colour finding cuts the other way. On colour the award winners are not the standard to reach: by Alexander's measure they are
two-step pages, and the lab is already ahead of most of them. The open choices are about how far to follow his plates into territory no
winner occupies: a mid-tone frame, a real second field, warm ground and a small cool partner, variation from real material. That would
make the archive look unlike both the web's default and the AI's default, which is what "not generic" asks. The strongest single thing
for both audiences is not a look at all: it is the one capability no archive read in this pass has, the quoted source opening beside the
moment the rabbi speaks it, with the way back exact.
