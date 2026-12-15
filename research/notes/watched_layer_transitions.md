# Watched: how layered sites move between their layers (working notes, in progress)

Method: Playwright Chromium (headless) in the workspace, through its proxy, 1440x900 and 412x915 (touch, mobile UA). Frames from
Chrome's screencast (a frame is sent whenever the screen changes, so the frame times are the moments the picture changed),
animations from document.getAnimations() polled every 30 ms, scroll position and address before and after. Scripts and frames:
/tmp/claude-0/s/649138669794/scratchpad/web/watch/ (not in the repo). Caveat on times: every request goes through the workspace
proxy, so network waits are longer than at home; animation durations and easings are exact, waits are upper bounds.

## Rijksmuseum Collection Online (Webby 2025 Best UI, per the first report)
Journey: search "rembrandt" (gallery grid) -> The Jewish Bride -> the artist link on the object page -> Back -> Back.
| Step | Address | Persists | Moves / fades | Replaced | First change / settled | Back |
|---|---|---|---|---|---|---|
| grid -> object | own URL (/en/collection/object/<slug>--<id>) | top bar (its first item turns from "Collection" to "< Back") | painting fades in from a grey slate, blurred first, then sharpened by deep-zoom tiles | whole grid; the thumbnail does NOT grow into the big picture | hover overlay at once; grey slate ~1.5-2.3 s; painting 2.4-3.0 s | - |
| object -> artist | search URL with a facet in the query | search bar at the bottom of the screen; the artist appears as a chip inside it | 250 ms opacity fades on header and controls (linear/ease) | object page | ~0.1 s fade, grid ~1.5-2.5 s | - |
| Back to object | same URL | - | loader spinner then image | - | 1.8 s | scroll restored exactly (1580) |
| Back to grid | original query URL | search box with "rembrandt" still in it | thumbnails blur-up: grey, then blurred previews, then sharp (~0.4 s, 400 ms opacity ease on each image) | - | grey 0.5-0.8 s, blurred 1.3 s, sharp 1.8 s | desktop: same scroll (67) and same query; phone: landed 935 px lower than it left (1640 -> 2575) |
Phone: same journey; tap flashes the card blue for ~100 ms (feedback), then the grey slate with Back, then a slow fade of the painting.
Experience: a clean cut, with the grey slate as a "curtain". Place is kept by the single search bar that stays at the bottom across
every layer and by exact scroll restoration on desktop. No visible connection between the thumbnail and the big picture: you trust the title.

## Sefaria (no design award found in the first pass; here as the closest relative of "the source beside the words")
Journey: Genesis contents page -> Start Reading (chapter 1) -> tap verse 3 (connections panel) -> Commentary -> Rashi -> Back x3.
(A donation pop-up covered the contents page on arrival and had to be closed first; a cookie notice and an "assistant" chat box
stayed over the reader the whole time.)
| Step | Address | Persists | Moves | Replaced | First / settled | Back |
|---|---|---|---|---|---|---|
| contents -> chapter | /Genesis.1 | top bar | nothing animated (getAnimations empty) | page body | 0.24 s / 1.5 s (text arrives in pieces) | - |
| verse -> panel | /Genesis.1.3?with=all | the verse, now tinted, stays where it was; the chapter text keeps its place | nothing slides: the text column snaps from 1440 to 979 px wide and the 461 px panel appears in one frame | - | 0.47 s / 0.9 s (icons and counts fill in) | - |
| panel -> Commentary -> Rashi | ?with=Commentary ConnectionsList, then ?with=Rashi | the verse and its tint, the chapter | none | panel contents only | 0.25-0.33 s, one frame | each Back undoes one panel step, verse tint kept |
| Back from first panel | /Genesis.1 | chapter | none | panel closes in one frame | 0.2 s | panel gone, text back to full width |
Phone (412): the panel is a sheet over the lower half; the tapped verse stays visible above it with a strong blue flash fading to a
pale tint in about 50 ms. One Back closes the sheet.
Experience: nothing moves, yet you never lose the verse, because the source opens beside (or under) the words and the words never
leave. Every panel state is an address, so Back walks out one step at a time. The cost is that the column reflows without warning
on desktop.

## Ink & Switch (no web award found; here as the reference the client named, for its essays with side notes)
Journey: essay index -> "Local-first software" -> its contents link to section 3 -> Back -> Back.
| Step | Address | Persists | Moves | Replaced | First / settled | Back |
|---|---|---|---|---|---|---|
| index -> essay | /essay/local-first/ (full page load) | nothing (new document) | the link turns red on press; title text and the logo arrive about 0.5 s after the body (late font) | everything | 0.24 s (press colour) / 1.9 s new page / 2.6 s fonts | - |
| contents link -> section 3 | #3-the-network-is-optional | - | none: one-frame jump, scroll-behavior auto, heading lands flush at the top with nothing above it | - | 0.4 s, one frame | back to exactly 849 px, one frame |
| Back to index | /essay/ | - | - | page | 0.26 s | scroll restored exactly (1072) |
Side notes: 19 asides, each 200 px wide in a right margin (x 968) beside the text column (about 290-910 px), level with the paragraph they
belong to; always visible, never a click away, never a pop-up. (Phone run not done for this site.)
Experience: no motion at all, and it still works because the notes sit at the level of their words and because every jump has an
address that Back undoes exactly. A jump to a section gives no hint of where in the essay you landed.

## Linear changelog (awards not checked in this pass)
Journey: /changelog (scrolled to 1845 px) -> one entry -> Back. Client-side routing (same document; the top bar node survives).
| Step | Address | Persists | Moves | Replaced | First / settled | Back |
|---|---|---|---|---|---|---|
| list -> entry | /changelog/2026-11-12-bring-your-own-key | top bar (same node) | one 200 ms ease-out animation on a small element; the page body swaps in one frame | body | 0.53 s, one frame | - |
| Back | /changelog | top bar | same | body | 0.54 s, one frame | scroll restored exactly (1845) |
Found in its stylesheet: rules that switch OFF the default view-transition cross-fade on the root (::view-transition-old/new(root)
animation none) and a reduced-motion rule for every transition group. So the site has View Transitions wired in and deliberately
gives the whole page no fade; only named parts may move. The entry page carries a "< Changelog" link top left, a date and Share.
Experience: instant and calm; you feel nothing move, and Back puts you back on the same line of the list.

## Are.na (no major web award found; here because its "connections" are the nearest thing to "the same idea in another lecture")
Journey: a public channel (21 blocks, scrolled 500 px) -> one block (a quotation) -> one of the other channels it is connected to -> Back -> Back.
| Step | Address | Persists | Moves | Replaced | First / settled | Back |
|---|---|---|---|---|---|---|
| channel -> block | /block/<id> | the channel stays mounted underneath at the same scroll (500) | overlay fades in (125 ms ease-in), dialog content on a 400 ms linear keyframe | the screen is covered by a full-window dialog: the block large on the left, on the right its title, who added it, and "Connections": the other channels holding it, with owners and dates | hover "Connect" button 0.2-0.5 s; dialog ~2.3 s (network) | - |
| hover on a connection | none | dialog | a preview card of that other channel (a few thumbnails, title, owner) appears beside the link | - | immediate | - |
| block -> other channel | /<user>/<channel> | top bar | 500 ms linear loading shimmer on placeholders | dialog and channel both | 0.4 s / 2.9 s | - |
| Back to block | /block/<id> | - | overlay 125 ms, 500 ms fade, 150 ms transform on the dialog | - | 0.17 s / ~3 s | dialog reopens over the first channel, scroll still 500 |
| Back to channel | /alchimie... | the grid never left | dialog fades out (overlay 125 ms ease-in) | - | 0.08 s / 0.7 s | same scroll (500), no reload |
Experience: the item opens as a layer over the list, so closing it costs nothing; and every item lists the other places it lives,
with a preview on hover, so stepping sideways is a choice you can see before you make it.
Phone (412): the tapped card flashes blue, the screen then shows a full-height skeleton (grey bars where text will be) at 1.26 s
and the block at 1.7 s, the block on top and its connections under it in one column. Back returns to the same scroll (500).

## The Public Domain Review (no award checked; a long illustrated essay site with endnotes, here as a near relative of a lecture's article)
Journey: essays index (scrolled 1168) -> "Soldiers of Misfortune" -> footnote 1 -> the figure link (#img-0) -> Back x3.
| Step | Address | Persists | Moves | Replaced | First / settled | Back |
|---|---|---|---|---|---|---|
| index -> essay | /essay/soldiers-of-misfortune/ (same document) | top bar with section links and social icons | none | body | 0.02 s (press) / 0.66 s | - |
| footnote 1 | #fn1 | top bar | 300 ms ease opacity on the small anchor links; the page jumps about 20,000 px in one frame to the endnote list at the bottom | the paragraph being read leaves the screen entirely | 0.1 s / 0.44 s | - |
| figure link | #img-0 | top bar | one-frame jump up to the figure (it is a scroll, not a viewer); image settles 0.7 s | - | 0.07 s / 0.69 s | - |
| Back, Back | #fn1, then the bare address | - | one-frame jumps | - | 0.04-0.3 s | **the reading place is lost**: the press on footnote 1 was made at 1,427 px; the last Back landed at 21,403 px, among the endnotes, not at the paragraph |
| Back to index | /essays/ | - | - | - | 0.27 s | scroll restored (1170) |
Experience (a failure worth copying the lesson from): a note in a long essay is a trip to the bottom of a 21,000 px page; you lose
the paragraph you were reading and Back does not bring it back. Compare Ink & Switch, where the same kind of note sits in the margin
level with its words, and Sefaria, where the source opens beside the verse.

## Sites not driven, and why
awwwards.com answered 502 to the starter (left alone, as the rules say). The Cleveland Museum of Art collection search printed no
artwork links to the text reader (the page builds its results in script), and I did not go further for time. Letterform Archive,
The Pudding, Stripe Press, Apple's web player, the Internet Archive and the BBC were not attempted, for time; a separate helper has
screenshots of some of them in the same folder, but I took no behaviour from those. Ink & Switch, Linear and the Public Domain
Review were watched only at 1440 px; Rijksmuseum, Sefaria and Are.na at both 1440 and 412 px. All runs headless: the Rijksmuseum's
deep-zoom painting drew slowly and its times may be worse than on a real machine with a graphics card.

## Across the sites

### Takeaway
None of the six watched sites carries the visible connection by motion. Not one grew a thumbnail into the item, morphed a title, or
cross-faded the whole page; Linear's stylesheet even switches the default whole-page cross-fade off. The connection is carried by
three still devices: the source or note opening BESIDE the words while the words stay put (Sefaria, Ink & Switch), the item opening
as a LAYER OVER the list so the list is never unmounted (Are.na), and EXACT Back (every state an address, scroll restored to the
pixel). Motion, where present, is short and small: 50-500 ms, mostly 125-400 ms, on opacity.

### Recurring devices, ranked by how often seen and how well they worked
| Device | Seen on | How well |
|---|---|---|
| A persistent top bar that survives every layer (same node in client-routed sites) | all 6 | Works, but says little about "where am I" by itself; only the Rijksmuseum changes it (its first item becomes "< Back" inside an item) |
| Every layer and panel state has its own address; Back undoes one step | all 6 (Sefaria even for each panel filter: ?with=all, ?with=Commentary, ?with=Rashi) | Very well where scroll is also restored |
| Scroll restored exactly on Back | Rijksmuseum desktop, Sefaria, Ink & Switch, Linear, Are.na, PDR index | Excellent; failures were Rijksmuseum on the phone (935 px off) and PDR after a footnote (20,000 px off) |
| The thing you came from stays visible while the deeper thing opens | Sefaria (the verse, tinted, beside its commentary panel; above its sheet on a phone), Are.na (the channel stays mounted under the dialog), Ink & Switch (notes in the margin, nothing hides) | The strongest device watched: nothing to remember, nothing to rebuild on Back |
| "Where else this lives" listed inside the item, with a preview on hover | Are.na (connections: 230 other channels, each with owner and date; hovering one shows its thumbnails) | Strong, and the nearest thing to "the same idea in another lecture" |
| A small labelled way up ("< Changelog", "< Back") at the top left of an item | Linear, Rijksmuseum | Works; a one-word breadcrumb |
| One tool that stays put across all layers | Rijksmuseum (the search bar at the bottom keeps the query, and a chosen artist shows as a chip inside it) | Works as a trail of what you asked |
| A loading curtain: grey slate, skeleton bars or blurred preview images | Rijksmuseum (slate, then blur-up thumbnails on Back), Are.na phone (skeleton) | Better than a white flash, but it IS the slate wiped, for 0.5-1.5 s |
| Shared-element movement, view-transition-name, FLIP | none of the 6 | Not seen once (view-transition-name was empty on every element sampled) |

### Durations and curves that recur
- Press feedback: the tapped card flashes (Sefaria, Are.na, Rijksmuseum on the phone) within about 0.1-0.2 s; a link turns colour (Ink & Switch).
- Small change (an overlay, a button, a control): 50-250 ms on opacity; Are.na 125 ms ease-in on its dim layer, 50 ms on menus;
  Rijksmuseum 250 ms linear/ease on its bars; Linear 200 ms ease-out; PDR 300 ms ease on anchor links.
- Panel or layer: Sefaria 0 ms (appears in one frame, column reflows); Are.na's dialog 400 ms linear keyframe with 125 ms dim, and
  on reopening 500 ms opacity with a 150 ms transform. Rijksmuseum images 400 ms opacity ease; one panel used cubic-bezier(0.16, 1, 0.3, 1)
  for 400 ms (a fast start, long soft landing).
- Full change of layer: no animation at all on any site; what a person sees is press feedback, then a wait (network, 0.2-2.5 s
  here through the proxy), then the new layer appears in one frame or fades in its images.

### What the best do on Back
Return to the same pixel, with the same query, filters and open panel (Linear, Ink & Switch, Sefaria, Are.na, Rijksmuseum desktop);
Are.na does it for free because the list underneath never went away; Sefaria walks back through each panel step before closing it.

### What differs on a phone (412 px)
Sefaria turns the side panel into a sheet over the lower half with the verse still visible above it; Are.na makes the item a
full-screen page with its connections below the item; the Rijksmuseum keeps the search bar at the bottom, but its Back landed 935 px
away from where the person left. Every phone run showed a clear tap flash before anything else.

### What the worst get wrong
1. The Public Domain Review: a note sends you 20,000 px away and Back never returns you to your paragraph.
2. The Rijksmuseum on a phone: Back to the grid lands in the wrong place; on any size, grid to painting goes through an empty grey
   screen for 1-2 s and nothing on it says which picture you chose except a small caption at the bottom right.
3. Sefaria on arrival: a donation pop-up over the contents, a cookie notice and an assistant box all on top of the text: a pop-up on
   a pop-up before the first layer can be used.

## For the donor and the rabbi (addendum 5)
A donor sees production value in the still devices more than in motion: the source appearing beside the very words, a list of
every other lecture where the same idea comes up (Are.na-style), and Back that lands to the pixel are things a viewer notices in a
one-minute demonstration. A rabbi judging it as software for his own recordings will judge Back and place-keeping most of all; the
PDR failure (a note that loses the paragraph) is exactly what would lose him.

## What this means for the lectures site
Each rule is testable in a headless browser with the scripts in /tmp/claude-0/s/649138669794/scratchpad/web/watch/.
1. **A quoted source opens beside its words; the words never move.** On the lecture page and the article page, opening a source must
   leave the quoted paragraph at the same screen position (test: the paragraph's top changes by 0 px). (Sefaria, Ink & Switch; PDR is the counter-example.)
2. **Never send a note to the bottom of the page.** Sources, fact checks and Hebrew-index entries are shown in the margin or panel,
   never by jumping to an endnote list. (PDR lost a 1,427 px reading place to 21,403 px.)
3. **Every layer state has an address, and Back undoes exactly one step.** Panel open, panel filtered, source chosen, canvas dial,
   lecture moment: each a URL or query, as Sefaria does with ?with=. Test: n clicks in, n Backs out, identical screenshots.
4. **Back restores scroll to within 10 px, on desktop and on a phone.** Test both widths; the Rijksmuseum failed only on the phone.
5. **Open one lecture from All lectures as a layer over the list when the list matters** (Are.na), or at least keep the list's
   filters, view and scroll in the address so Back rebuilds it in one frame (Linear, Rijksmuseum). Test: Back to All lectures shows the same card under the pointer.
6. **"The same idea in another lecture" is a list inside the item, with a preview on hover**: lecture title, time, the sentence;
   choosing one is a sideways step with its own address (Are.na connections). Test: hover shows the passage without navigation.
7. **One small way up at top left of every deeper layer**, naming the layer above ("< All lectures", "< Genesis 1:3 in this lecture"),
   as Linear and the Rijksmuseum do. The current menu bar alone does not say where you are.
8. **Keep one instrument fixed across layers.** For this site it is the player bar (and, on canvas pages, the canvas bar): same node,
   same place, through lecture, article, audio and source layers, as the Rijksmuseum keeps its search bar. Test: the element is the same DOM node before and after.
9. **No whole-page cross-fade.** Change layers in one frame (Linear switches the root fade off); if anything moves, move only the
   one named thing that carries over (the lecture title, the step bar), and keep it under 300 ms.
10. **Small changes 120-250 ms on opacity; panels and drawers 0-400 ms; nothing longer than 500 ms**, and all of it off under
    reduced motion (the range every watched site stayed within).
11. **Press feedback within 100 ms** on every card and source word (tint the tapped paragraph, as Sefaria does), because the wait
    for the next layer is where the slate feels wiped.
12. **While a layer loads, show its skeleton in the place it will occupy, never an empty grey screen** (Are.na's phone skeleton vs
    the Rijksmuseum's 1-2 s blank slate).
13. **On a phone the source is a sheet over the lower half with the quoted words still visible above it** (Sefaria), not a new page.
14. **Nothing pops up over a first visit.** No notice, banner or helper box may cover the first screen of All lectures or a lecture
    (Sefaria's stacked pop-ups); the donor's first screen in particular.
15. **A lecture's path to publication is one bar that stays put while its stations change** (the step bar as the persistent
    instrument of rule 8), each station its own address so Back walks back through the stations one at a time (rule 3).
