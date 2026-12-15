# Principles of the best collaborative software, for a small group working at different times around recorded lectures

Written 10 December 2026. Source pages were read through a fetch service that returns summaries of pages, not the raw pages, so every claim below rests on what that summary said; where a summary said a page did not cover something, it is in Gaps and not asserted. Product pages change: each source's own date is given where the page showed one (many did not). Wording is paraphrased throughout.

Evidence labels used: **[maker]** the tool's own write-up or help page; **[research]** a published study or framework; **[third]** someone else describing the tool; **[inference]** mine.

## 1. Which tools are held to be best made, and on what evidence

### Takeaway
I did not find a single authoritative ranking; the evidence for "best made" is thin and mixed (awards, designers' talk, makers' own pages). The tools that recur and that have documented design reasoning are Figma, Linear, Google Docs, Frame.io, Hypothesis, Are.na, Zed, Basecamp, and (as research prototypes) Ink & Switch's Muse and Upwelling. The earlier pass already covers awards for websites; I did not re-verify awards for collaborative tools.

### Cited Findings
- The earlier pass in this repo names Figma, Linear and Muse as references and gives no award evidence for them; that file's claims about awards are for websites, not tools — [notes/reports/Layers, transitions and living structure.md](file:///home/claude/yaffe-lectures/notes/reports/Layers,%20transitions%20and%20living%20structure.md) [repo file, not a web source].
- Figma tried making "follow the presenter" mandatory and found it felt wrong, so it became opt-in: clicking someone's avatar joins their view, and you can leave without affecting anyone — [Figma blog, Evan Wallace, Sept 2016](https://www.figma.com/blog/multiplayer-editing-in-figma/) [maker].
- Hypothesis cites large institutional gains, but nearly all the numbers come from its own case studies without methods; only one of the items it lists is peer reviewed — [Hypothesis, "Does social annotation improve student engagement"](https://web.hypothes.is/learn/does-social-annotation-improve-student-engagement-what-the-research-shows/) [maker, vendor claims].
- Popularity as evidence of enjoyment: Kindle's public highlights show readers do share and converge on passages, but this is a dataset of what became public, not a study of whether people enjoyed it — [UCL, "Commonplacing the Public Domain"](https://discovery.ucl.ac.uk/10132468/1/Commonplacing%20the%20Public%20Domain%20Discovery.pdf) [research].

### Inferences
- Treat "best" here as "best documented design reasoning", not "most awarded". The strongest reasoning is in Ink & Switch (private/shared layers), Gutwin and Greenberg (awareness), Hypothesis (anchoring) and Frame.io/Descript/SoundCloud (comments on time).

### Gaps
- No award evidence found for tldraw, Excalidraw, Miro, Freeform, Heptabase, Kinopio, Obsidian Canvas, Milanote, Scrintal, Coda, Craft, Height, Readwise Reader, Genius, Medium, Loom, VS Code Live Share. I did not search for them; this is a coverage gap, not a finding. Notion and GitHub were only searched, not read (see sections 2 and 5).

## 2. The strongest tools: layers, moving between them, what stays visible

### Takeaway
Across the tools I could read, the layers are the same few: the content; comments pinned to a place in the content; proposed changes; history; presence; and a private-to-shared dimension. The best ones keep the content on screen while any layer is used, and make each layer visible as a mark on the thing itself.

### Cited Findings
Summary table (all rows from the cited source only):

| Tool | Layers it has | Move between | What stays visible | Source |
|---|---|---|---|---|
| **Figma** | Live cursors and selections of everyone present; avatars top right; follow mode | Click an avatar to follow; stop to leave | The file stays; following is per person and opt-in | [Figma blog 2016](https://www.figma.com/blog/multiplayer-editing-in-figma/) [maker] |
| **Google Docs** | Edit text; suggestions (proposed insertions and deletions); comment threads on a range; four view modes of suggestions | Switch view: inline, all accepted, none accepted, default for your access | A comment is tied to a start-end range given at creation; threads carry resolve, reopen and assignee actions | [Google Docs API guide](https://developers.google.com/workspace/docs/api/how-tos/suggestions) [maker] |
| **Frame.io** | Comment as a card plus a bubble on the timeline; range comments; pinned on-screen spots; drawn annotations | Click a card to jump to its timecode; click a range card to play only that span; Esc back to full play | Typing a comment pauses playback; hashtags group comments; filters narrow the list | [Frame.io help](https://help.frame.io/en/articles/9105251-commenting-on-your-media) [maker] |
| **Descript** | Comments on selected transcript words; mentions; resolved comments archived | Resolve moves a comment out of the text into an archive that can be restored | Tagged people get an email with the comment; comments do not survive duplicating a composition | [Descript help](https://help.descript.com/collaboration/project-comments) [maker] |
| **SoundCloud** | Comments pinned to a point on the waveform; replies; tags notify | Click the empty space under the waveform at a time to comment | The comment sits at its moment on the waveform | [SoundCloud help](https://help.soundcloud.com/hc/en-us/articles/115003566008-Commenting-basics) [maker] |
| **Hypothesis** | Annotations as a layer over any web page; page notes; orphans tab | Sidebar over the page; Orphans tab shows only when a page has orphans | Highlights sit on the original words | [Fuzzy anchoring](https://web.hypothes.is/blog/fuzzy-anchoring/), [Orphans](https://web.hypothes.is/blog/showing-orphaned-annotations) [maker] |
| **Are.na** | Blocks, channels, connections; no likes, only connecting | "Connect" puts a block in a channel; a channel header lists where the channel appears | Every connection is made by a person; the page I read did not show how connections appear on a block | [Are.na help](https://help.are.na/docs/getting-started/connections) [maker] |
| **Zed channels** | Persistent channels with nested subchannels, a Markdown notes file, shared projects, voice; follow a collaborator's cursor, scroll and file changes in one pane | Follow in one pane while working alone in another | Channel notes can be read without joining a call; avatars show who is active in each channel; channels start private to their creator; guests are read-only | [Zed docs](https://zed.dev/docs/collaboration/channels) [maker] |
| **Basecamp** | One inbox merging three: "Hey!" (posts, comments, assignments, mentions), pings, chat | One menu with Direct Messages, New for You, Previous Notifications, and a full history ("Heystack") | After reading, an item moves to Previous Notifications, still findable | [Signal v. Noise, Basecamp 3 redesign](https://signalvnoise.com/svn3/basecamp-3-redesign-phase-1-new-nav-and-a-unified-hey-inbox/) [maker] |
| **Linear** | Issues; an Inbox of key events on issues you follow; Priority tab by default | Snooze, mark read, unsubscribe | Inbox holds up to 2,000 open items; it does not let you archive or choose which items reach it | [Linear docs, Inbox](https://linear.app/docs/inbox) [maker] |
| **Muse (Ink & Switch)** | Boards inside boards; excerpts with a "wormhole" to their source; a shelf | Zoom in and out; wormhole returns you to where you were when you let go (a "peek") | The shelf moves with you at every zoom; excerpt's source highlighted | [Ink & Switch, Muse](https://www.inkandswitch.com/muse/) [maker] |
| **Upwelling (Ink & Switch)** | Layers: every edit lives in a layer; unmerged layers are private drafts; a draft can be shared for live editing; a shared stack holds history | Switch between final text and highlighted changes at any time; compare against any earlier point | Each contributor's edits in a distinct colour; deletions shown as a small marker revealing text on hover; accept or discard a whole draft like a pull request | [Ink & Switch, Upwelling](https://www.inkandswitch.com/upwelling/) [maker] |
| **Wikipedia/MediaWiki** | Page history, diffs, talk pages, watchlist | — | Not read; my fetch of the MediaWiki help page failed | see Gaps |

### Inferences
- The pattern worth copying: **the comment is a mark on the content that is also a row in a list** (Frame.io card and bubble; SoundCloud waveform; Google range). Both directions work: click the list row to go to the place, click the place to find the row.
- Nesting is made legible by Muse's wormhole: the thing you left is where "back" lands you. This matches the repo's own canvas rule that a card links back to its source moment.
- Are.na's "connect, not like" is the closest model for his cards: one thing in many places, made by a person, never by popularity. I could not confirm how it shows a block's other homes (see Gaps), so verify before copying.

### Gaps
- Not read: Notion page history, comments and synced blocks (search returned only help index pages); GitHub review and suggestions; Figma Dev Mode and branching docs (search returned only help indexes); Miro, Freeform, tldraw's UI, Heptabase, Obsidian Canvas, Readwise Reader, Genius, Perusall's own interface, Loom, VS Code Live Share, Coda, Craft.
- Wikipedia's tools: page found, content not retrieved. Facts about talk pages and watchlists above are therefore absent, not just uncited.

## 3. Presence and awareness, same time and different times

### Takeaway
Research says the cheapest awareness is the kind the work itself gives off, not status the person must type. For people who are rarely online together, the framework's **past-oriented** elements (what happened, who did it, when, how it reached this state) matter more than live cursors, and the research on asynchronous change awareness says exactly what to show.

### Cited Findings
- Gutwin and Greenberg's workspace awareness has present elements (who: presence, identity, authorship; what: action, intention, artifact; where: location, gaze, view, reach) and past elements (action history, artifact history, event history, presence history, location history). They deliberately leave out the future — [Gutwin and Greenberg, "A Framework of Awareness for Small Groups in Shared-Workspace Groupware", University of Saskatchewan tech report, 1999](https://www.cs.usask.ca/faculty/gutwin/1999/WA-theory/Theory-submitted-TR.html) [research].
- They name three ways awareness is gathered: consequential communication (information from a person's activity), feedthrough (information that objects give off when they are changed), and intentional communication (deliberate signals) — same source [research]. They note update rates should match how fast each element actually changes — same source.
- Dourish and Bellotti (CSCW 1992) argued for "shared feedback": show people's activity passively inside the workspace, which costs the doer nothing and lets the reader pick what is relevant. Their example: change bars. They suggest it may extend to persistent, semi-synchronous workspaces. Their ShrEdit study found groups coordinated fluidly without imposed roles — [Dourish and Bellotti 1992](https://www.dourish.com/publications/1992/cscw92-awareness.pdf) [research]. (The term "feedthrough" is not in that paper; it is Gutwin and Greenberg's.)
- Tam and Greenberg (2004/2006, asynchronous change awareness) list what people need when they come back: who changed something and who has seen it (seeing that a collaborator viewed work without objecting can imply acceptance), what was done and its link to higher goals, when and in what order, where, how (step by step or outcome), and why (which systems rarely capture except through author notes). Techniques surveyed: visual diffs, margin notes, highlighting changed content, overviews and miniatures, animated replay of edits, version histories. Their own prototype was critiqued, not user-tested; the framework is unvalidated. They cite earlier TeamWave work where users could not tell whether anything had changed since their last visit — [Tam and Greenberg, IJHCS 2006](https://cspages.ucalgary.ca/~tam/research/2006/ChangeAwareness-IJHCS06.pdf) [research].
- Erickson and Kellogg's "social translucence": make activity visible enough that people can see and be seen, so they adjust and are accountable, but not fully transparent; some ambiguity is useful. Their Babble chat showed people as dots that move toward the centre when active and drift back out over about 20 minutes, with a timeline of activity — [CACM, Erickson and Kellogg](https://cacm.acm.org/research/social-translucence) [research; the page showed no date, the underlying paper is ACM TOCHI 2000].
- Figma shows the cursor and selection of everyone active, plus avatars top right — [Figma blog 2016](https://www.figma.com/blog/multiplayer-editing-in-figma/) [maker].
- Presence is, in Liveblocks' model, temporary state not saved with the document, removed when the connection ends; server-set presence expires after a time-to-live in seconds — [Liveblocks docs](https://liveblocks.io/docs/products/sync/presence.md) [maker].
- Cursor numbers: one Liveblocks article uses 120 ms as an example throttle between cursor updates, reports real intervals varying by about 5 to 15 ms, and says sending every millisecond is wasteful since a blink takes over 100 ms. It compares CSS transitions (linear easing looks better than ease), spring physics, and spline interpolation; it states no frame rate and no default throttle — [Liveblocks, "How to animate multiplayer cursors"](https://liveblocks.io/blog/how-to-animate-multiplayer-cursors) [maker].
- Upwelling's reason for private drafts: real-time collaboration can make writers feel watched — [Ink & Switch, Upwelling](https://www.inkandswitch.com/upwelling/) [maker].

### Inferences
- For two people rarely online together, the mapping is: **presence history** (when each was last here, where) and **artifact history** (how this card or paragraph got to its state) are the live features; live cursors are a luxury.
- "Not feeling watched" has two sources: Upwelling (private first) and Erickson (translucence, not exact). A "last here on Tuesday" line is translucent; a live per-keystroke feed is not.
- The numbers I found are for real-time cursors only. They are irrelevant for a site with whole-record saves, except as a reminder that presence is ephemeral and should not be stored with the record.

### Gaps
- No published number for how long Figma or Google keep a presence mark after someone goes quiet beyond Babble's roughly 20-minute fade. Figma's cursor chat and observation mode details were not retrieved.
- The Tam and Greenberg paper evaluated no real users; I found no user-study evidence on what change-awareness displays people actually prefer.

## 4. Arriving late and arriving often

### Takeaway
What I could document for newcomers is **history that can be read** (diffs, replay, named drafts with titles) and for regulars is **an inbox that remembers read items and never loses them**. Evidence for "jump back in", command palettes and remembered state in specific tools was not retrieved.

### Cited Findings
- Upwelling keeps the whole history on a shared stack, lets a reviewer compare the current draft with any earlier point, and gives each draft a purposeful title — [Ink & Switch, Upwelling](https://www.inkandswitch.com/upwelling/) [maker].
- Basecamp's inbox keeps what you read in "Previous Notifications" and a full history below it, so reading something does not make it vanish; the redesign folded three inboxes into one to lower mental load for newcomers too — [Signal v. Noise](https://signalvnoise.com/svn3/basecamp-3-redesign-phase-1-new-nav-and-a-unified-hey-inbox/) [maker].
- Zed channels persist, hold a Markdown notes file anyone can read without joining, and show who is active in each — [Zed docs](https://zed.dev/docs/collaboration/channels) [maker]; the page does not itself describe async use, so that reading is mine.
- Muse's peek: look inside by zooming, and the view returns when you let go — [Ink & Switch, Muse](https://www.inkandswitch.com/muse/) [maker].
- Tam and Greenberg's survey names animated replay of edits and highlighting changed content as known techniques for arriving late — [IJHCS 2006](https://cspages.ucalgary.ca/~tam/research/2006/ChangeAwareness-IJHCS06.pdf) [research].

### Inferences
- Two arrival modes need two different first things: the newcomer needs the **whole as it stands plus a way to see how it grew**; the veteran needs **their last place and what changed since**. Both can be the same line at the top: "since you were here (Tuesday): 3 cards, 1 note", opening to the diff; for someone who has no last visit, the same line reads as the page's short history.
- A pinned "start here" note is the cheapest version of Zed's notes file. [inference; I found no study of how well pinned start-here notes work]

### Gaps
- Not retrieved: Notion and Google Docs named versions, Figma named versions, Linear project updates, command palettes, deep links to exact state in any tool, and any study of which of these people actually use. I cannot say which are "praised" or "known to fail" from evidence in hand.

## 5. Comments tied to a place, and what happens when the place changes

### Takeaway
There are two honest strategies: fixed ranges (Google, Descript) and re-finding by quoted text (Hypothesis). The one tool I could read that handles change on purpose is Hypothesis, and the one lesson that stands out is that **orphaned notes should be shown, not hidden**.

### Cited Findings
- Hypothesis stores three descriptions of each highlight (a DOM range, a character offset into the page's text, and the quoted text with about 32 characters either side) and re-finds it by trying them in order: DOM path, offset, then a two-step fuzzy search around the before and after text, then a fuzzy search of the quote alone — [Hypothesis, "Fuzzy anchoring"](https://web.hypothes.is/blog/fuzzy-anchoring/) [maker].
- Annotations that cannot be re-found are orphans. Hypothesis first hid them, which made a reader's notes seem to have vanished and made shared links show nothing; since client 1.2.0 they show in an Orphans tab, only when a page has some. It planned to archive annotated pages so orphans could link to earlier text — [Hypothesis, "Showing orphaned annotations"](https://web.hypothes.is/blog/showing-orphaned-annotations) [maker; undated page].
- Google Docs anchors comments to a start and end index at creation; threads can be resolved, reopened or assigned; a suggestion thread can be accepted or rejected; only the author may delete a comment thread whose head post is theirs — [Google Docs API guide](https://developers.google.com/workspace/docs/api/how-tos/suggestions) [maker].
- Descript: resolving a comment moves it out of the script into an archive where it can be restored; comments do not follow when a composition is duplicated; the help article does not say what happens to a comment when its words are edited or deleted — [Descript help](https://help.descript.com/collaboration/project-comments) [maker].
- Frame.io: a comment is a card plus a timeline bubble; range comments play only their span; anchored comments can be hidden from the player settings; hashtags group comments — [Frame.io help](https://help.frame.io/en/articles/9105251-commenting-on-your-media) [maker].
- SoundCloud: a timed comment is pinned to a point on the waveform and replies hang from the commenter's avatar there — [SoundCloud help](https://help.soundcloud.com/hc/en-us/articles/115003566008-Commenting-basics) [maker].
- Notification overload: Linear's Inbox opens on a Priority tab, offers snooze and unsubscribe, and says it neither archives nor lets you choose which items arrive; it caps open items at 2,000 — [Linear docs](https://linear.app/docs/inbox) [maker]. Basecamp's answer was fewer inboxes — [Signal v. Noise](https://signalvnoise.com/svn3/basecamp-3-redesign-phase-1-new-nav-and-a-unified-hey-inbox/) [maker]. I did not find Linear's or Basecamp's own wording on "calm".

### Inferences
- For a transcript that is fixed once built, Hypothesis's three-description idea is cheap: store the lecture, the time, a paragraph index and a short quote with context. If the transcript is later corrected, the quote re-finds the place; if not found, list it as "moved" with its quote, never drop it. [inference built on Hypothesis's method]
- A time stamp is a stronger anchor for audio than any word match; keep both.

### Gaps
- What Google Docs does visually to a comment when its text is deleted: not retrieved.
- No evidence retrieved on thread-resolution norms beyond the tools' own buttons.

## 6. Private, shared, published

### Takeaway
The best-documented model is Upwelling's: private by default, offered when ready, with each offer a titled, whole unit that is accepted or declined as a whole. Zed does the same at the channel level (private to creator until members are added).

### Cited Findings
- Upwelling: unmerged layers are private drafts; a draft can be shared for live editing; merging puts it on a shared stack with the full history; each draft has a title saying its purpose; drafts are independent; reviewers can accept or discard a whole draft like a pull request. Design findings: communicate and merge small drafts quickly rather than build clever conflict resolution; group edits into meaningful drafts rather than keystroke suggestions; automatic merge can miss meaning-level conflicts so a human review stays necessary; Google Docs forces a choice between a clean view and a reviewable one — [Ink & Switch, Upwelling](https://www.inkandswitch.com/upwelling/) [maker; those findings come from the team's own iteration and use].
- Zed: channels start private to their creator; adding members to a parent channel gives access to subchannels; guests read-only — [Zed docs](https://zed.dev/docs/collaboration/channels) [maker].
- Google Docs suggestions are proposed edits waiting for approval; accepting requires edit access, rejecting requires edit access or being the author — [Google Docs API guide](https://developers.google.com/workspace/docs/api/how-tos/suggestions) [maker].
- Figma's drafts and branches, Notion private pages, and GitHub's review flow were not read.

### Inferences
- For two to ten people who trust each other, the simplest model that matches the evidence is **three states on a card or canvas: mine, offered, shared**, with "offered" meaning "waiting for the other to take it in, with a title". Nothing needs to be merged by machine: the other person takes it or leaves it whole. [inference from Upwelling's findings]

### Gaps
- No evidence on how well private-then-offer works for non-technical users (Upwelling was tested by its own team and with writers' interviews; the page gives no study).

## 7. Conflicts, trust, and the honest minimum for a whole-record server

### Takeaway
Makers of real-time tools picked simple rules over clever ones (Figma: last writer wins per property; tldraw: one server holds the truth). For a site that saves whole records with a conflict check, the honest minimum is: never overwrite, keep the loser, tell the person.

### Cited Findings
- Figma (2016): simultaneous edits are independent unless they touch the same property of the same object, and then the latest wins. Multiplayer undo was called inherently confusing; the principle chosen was that undoing a lot, copying, then redoing back to the present leaves the document unchanged — [Figma blog](https://www.figma.com/blog/multiplayer-editing-in-figma/) [maker]. The fetched summary did not confirm server authority from that page.
- tldraw sync: a server-side room object holds the canonical document and relays edits over WebSockets; on Cloudflare, one Durable Object per room guarantees a single room instance and saves to its built-in SQLite; a version mismatch prompts a refresh. The page did not describe conflict reconciliation, presence, or offline — [tldraw docs](https://tldraw.dev/docs/sync) [maker].
- Upwelling: avoiding conflicts by talking and merging small drafts quickly beats sophisticated resolution — [Ink & Switch](https://www.inkandswitch.com/upwelling/) [maker].
- Linear's sync engine: the post I could read (Tuomas Artman, 29 June 2023) only announces a talk; it contained no design details — [Linear](https://linear.app/now/scaling-the-linear-sync-engine) [maker].
- Descript warns comments do not survive duplication, and Hypothesis shows silent loss (hidden orphans) confused readers — see section 5 [maker].

### Inferences
- The repo's own record already has a conflict check. The smallest feel-better step is **no silent loss**: on a 409, keep the other person's version AND the loser, show both, let the person choose, as the repo's canvas already does ("their writing kept, our canvas on top"). Figma's per-property rule suggests going one level finer: merge by card rather than by whole canvas, so two people touching different cards never collide. [inference; the data shape of the canvas is described in CLAUDE.md]
- Whole-record saves can still show "last saved by Father, Tuesday 9:12" and keep a history list; Upwelling and Tam and Greenberg both want history as a list of titled units, not keystrokes.

### Gaps
- Notion's data model post, Yjs/Automerge docs, PartyKit and Liveblocks storage docs were not read. No published latency budget for Figma/Linear was found.

## 8. Small groups studying a text together

### Takeaway
The evidence for social annotation is mostly positive but weakly controlled; the one study I read in detail shows participation decays and few comments are meaningful. Pairs and a visible teacher help; platform walk-throughs and examples matter.

### Cited Findings
- A study of annotation in an introductory programming course (112 students, Perusall): about 78% engaged with reading on average, over half took part in annotation, only about 20% wrote comments rated meaningful. Completion fell from 44% to about 21% and stayed under 20%. Students with meaningful annotation passed more often (81% against 56%), but this is correlation, since motivated students may do both. Bonus points encouraged participation; students found annotation time-consuming; few received a walkthrough; anonymous annotation added only a little. Authors recommend demonstrating the tool early with examples of good and poor annotations and considering stronger incentives — [arXiv 2407.10322, Building Collaborative Learning: Exploring Social Annotation in Introductory Programming, 2024](https://arxiv.org/html/2407.10322v1) [research; note the survey had only a 17% response rate].
- Hypothesis's own page: modest grading share linked to more reading at one university; peer interaction continued without waiting for the instructor, according to one faculty quote; annotation offered a lower-pressure way to speak for students uncomfortable in class. Mostly vendor-reported — [Hypothesis](https://web.hypothes.is/learn/does-social-annotation-improve-student-engagement-what-the-research-shows/) [maker].
- Kindle's public highlights show readers shaping shared passages: a highlight needs at least three independent matches to appear publicly, popular passages recur across editions, and highlighters appear to choose passages that stand alone — [UCL study](https://discovery.ucl.ac.uk/10132468/1/Commonplacing%20the%20Public%20Domain%20Discovery.pdf) [research].
- Project Zug, an online havruta platform: a case study of 13 interviews that concluded it formed a "digital havruta community of practice" with dynamic learning identities; the abstract gave no more detail — [Ben-Gurion University record](https://cris.bgu.ac.il/en/publications/collaborative-navigation-and-negotiation-of-jewish-texts-online-t/) [research, abstract only].
- Sefaria: collections group sheets, with one or more authors, and anyone can add a sheet to a collection; the page read did not describe co-editing roles or sharing — [Sefaria help](https://help.sefaria.org/hc/en-us/articles/20533111968540-How-to-Use-Sheet-Collections) [maker].

### Inferences
- What likely helps: a worked example on first view; a modest, visible reason to contribute (the teacher reading it); lowering the cost of a contribution to one tap on a moment (SoundCloud and Frame.io show this is a convention). What likely kills it: long threads, a blank box, no sign anyone reads. [inference; only the first two have support in the Perusall study]
- A Kindle-style "other students marked this" count is a cheap social signal but only works above a minimum group size; with five students use names, not counts. [inference]

### Gaps
- Chavruta-specific design findings; Perusall's own findings; Sefaria's findings on student contribution. Sefaria's own collaboration help (the "how do I let friends contribute to my sheet" article) was not retrieved.

## 9. Onboarding another group

### Takeaway
I have almost nothing from the best tools themselves here. The one directly relevant study point is that people in the Perusall study asked for an early demonstration with real examples; everything else below is inference.

### Cited Findings
- Perusall study authors recommend an early platform demonstration with examples of effective and ineffective annotations — [arXiv 2407.10322](https://arxiv.org/html/2407.10322v1) [research].
- Basecamp cut its navigation and merged inboxes partly to lessen intimidation for new users — [Signal v. Noise](https://signalvnoise.com/svn3/basecamp-3-redesign-phase-1-new-nav-and-a-unified-hey-inbox/) [maker].
- Zed's guests can look without being able to change anything — [Zed docs](https://zed.dev/docs/collaboration/channels) [maker].

### Inferences
- A second rabbi should meet **one real, finished lecture of the first rabbi's, already marked up** (with permission), not an empty shell: a worked example of the finished state beats an invitation.
- The same first screen must serve two judges (a donor and a rabbi): the first sees the whole and its polish; the second tests whether it works on his own recording. Both want to see the same sample lecture at its finest, then "add yours".

### Gaps
- NN/g's empty-state guidance could not be read (two fetches were refused by the fetch service's rate limit). No research on onboarding of rabbis or Jewish-text tools was found.

---

## What this means for the lectures site

Ordered by what they give for what they cost. (a) father and son, different times; (b) circle of students; (c) another rabbi.

1. **"Since you were here" line, per person, on every page that has a record.** Store a last-seen time per person per lecture and canvas; show "N new cards, N notes, N changes since Tuesday" opening to a list of what changed. For (a). Evidence: Tam and Greenberg's account of what returning people need and TeamWave's failure to answer "has anything changed?" (section 3); Dourish and Bellotti's change bars (section 3). Cost: one small KV record per person; whole-record saves are enough.
2. **Mark the change on the thing itself.** A card or paragraph new since your last visit carries a small mark; clicking it says who and when. (a, b). Evidence: Gutwin and Greenberg's feedthrough; Dourish and Bellotti's change bars. Cost: compare each item's saved time to the stored last-seen time.
3. **Every comment is a mark in the text and a row in a list, and either one takes you to the other.** On a lecture: a mark at its second in the seek line and on its paragraph. (a, b). Evidence: Frame.io, SoundCloud, Google Docs (section 2). Cost: the repo already has times and paragraph indexes.
4. **Store each anchor three ways: time, paragraph and a short quote with context.** If the transcript is corrected, re-find by quote; if that fails, show it under "moved" with its quote, never hide it. (a, b, c). Evidence: Hypothesis's fuzzy anchoring and its reversal on hiding orphans (section 5). Cost: three extra fields on each card or comment.
5. **Merge by card, never by canvas; on a conflict keep both and ask once.** Never overwrite silently. (a, b). Evidence: Figma's finer-grained last-writer rule and undo caution (section 7); Upwelling on small units; Hypothesis on silent loss. Cost: a change in how the canvas record is merged on a 409, no new infrastructure.
6. **Three states for anything someone writes: mine, offered, shared.** "Offered" carries a title and is taken in or declined whole by the other person. (a, b). Evidence: Upwelling's private-by-default titled drafts, accept or discard as a unit (section 6); Zed's private-until-added channels. Cost: one field per card; no merge algorithm.
7. **A titled history list for each canvas and article**, one line per save with who, when and a one-line "what" (the person may leave it blank). (a, c). Evidence: Upwelling's titled drafts and history stack; Tam and Greenberg's "why" is hardest to capture and usually comes from the author's note. Cost: the repo already keeps history; add a title field and a list view.
8. **A pinned "start here" note on each lecture and each canvas**, written by whoever knows it, readable without opening anything else. (a, b, c). Evidence: Zed's channel notes readable without joining (section 4); Perusall study's lack of a walkthrough (section 8). Cost: one text field.
9. **One-tap contribution at the moment being heard.** A student pressing a button in the seek line adds a note or question at that second, no blank-page form. (b). Evidence: SoundCloud and Frame.io conventions (section 2); Perusall study: effort and time are a reason people stop (section 8). Cost: small form; reuse the existing time anchor.
10. **Show where each note is, not who is online.** A "last here" line per person and a "last played to 14:20" mark on the seek line, instead of live cursors. (a, b). Evidence: Erickson and Kellogg's translucence, Babble's fading presence; Upwelling's finding that being watched stresses writers (sections 3 and 6). Cost: one timestamp and one second per person.
11. **Inbox by scarcity.** One list of "waiting for you", capped, read items kept below it, no push (consistent with the site's own rule against pushing). (a, b). Evidence: Basecamp's single inbox with Previous Notifications; Linear's Priority default and snooze (section 5). Cost: the "Waiting for you" strip already exists.
12. **Orphans and moved things get a visible tab, not silence.** Same as rule 4 for deleted lectures and re-cut transcripts. (a, b, c). Evidence: Hypothesis (section 5). Cost: reuse the filter the site already applies to deleted lectures.
13. **A worked example at first arrival.** A student opens the circle and sees one lecture already annotated by the teacher with two good notes and one good question, labelled as examples. (b). Evidence: Perusall study's recommendation to show effective and ineffective examples (section 8). Cost: write three notes.
14. **Following, as an opt-in view, not a mode.** A way to open someone else's canvas and see it as they saw it at their last save. (a, b). Evidence: Figma's opt-in follow, mandatory presenting felt wrong (section 2); Zed's follow per pane. Cost: read-only view of another person's saved record.
15. **Replay of how a canvas grew**, from its saved history: card by card, with a scrub bar, for a newcomer. (a, c). Evidence: Tam and Greenberg list animated replay as a known technique; Upwelling compares any earlier point. Cost: moderate; uses existing history. Caution: no evidence found on how often people use replays.
16. **Samples for another rabbi: one finished lecture, real, with his permission, plus an empty "yours" slot.** (c). Evidence: inference and the Perusall demo recommendation (section 9). Cost: curating one lecture.
17. **Guest view read-only by link, no account, for a student before joining.** (b, c). Evidence: Zed guests read-only (section 9). Cost: the site is behind Access with two emails, so this is a policy change, not code; keep it behind the owner's say-so.
18. **Where it touches the two first-screen audiences.** The donor sees rules 1, 2, 7 and 15 (a living record, nothing lost, history shown); the other rabbi tests 13, 16 and 4 (does it keep my own words safe and anchored). [inference]

Not recommended on this evidence: live cursors and typing indicators (no evidence for people who are rarely online together, and Upwelling's finding on being watched); automatic merge of text (Upwelling's own finding that meaning-level conflicts remain).
