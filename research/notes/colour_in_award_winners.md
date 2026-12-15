# Colour in award-winning websites, judged against Alexander's eleven colour properties

Deeper pass for the design lab, 10 December 2026. Companion to `alexander_colour.md` (what he says; Part 2's checklist is the
method here) and `alexander_colour_plates_measured.md` (what his own plates measure; its section 3 ranges are the yardstick).
Only numbers, hex values and my own descriptions are kept here; the screenshots stay in the scratch folder
(`/tmp/claude-0/s/649138669794/scratchpad/web/colour/shots/`, earlier ones in `.../web/shots/`). Per-site records with every palette:
`/tmp/claude-0/s/649138669794/scratchpad/web/colour_judged.json`; raw measures `.../web/colour/measures.json`; scripts
`shoot.js`, `shoot2.js`, `measure.py`, `judge.py` in `.../web/colour/`.

**Method.** Playwright Chromium through the workspace proxy, 1440 x 900, first screen and one inner page, cookie banners refused
("Reject all", "Decline all", "No, rather not", "Kun nødvendige"), welcome cards dismissed where they hid the content (Pentagram).
Nothing signed in, submitted or downloaded. Each screenshot: halved, converted to OKLab, k-means 8, clusters closer than 0.045
merged; per colour hex, share, L, C, h; ratios of shares; L of the two largest fields; strongest colour; hue families (chromatic
colours within 35 degrees); hue of the near-neutrals; local L standard deviation in 7 x 7 windows inside the largest field;
5th/95th percentile of L; share of pure white and pure black. Accents under 0.3% (buttons) were measured separately by hue and
chroma. Then every screenshot was looked at by eye and each property judged present / partly / absent. The verdicts are mine; the
numbers only check them.

## 1. Which sites, what each measures, and how each fares on the eleven properties

### Takeaway
Fourteen sites with a confirmed award were seen; a fifteenth (Igloo Inc) and a sixteenth (SMK Open) could not be pictured. The
winners score far lower on Alexander's colour properties than his plates or than the client's Bound palette: the median winner has
two or three properties fully present, and the commonest pattern is one near-white or near-black ground of about 80% with a single
vivid accent under 2%. Nordiska museet, Rijksmuseum and Spotify come closest; Dropbox Brand, The Pudding and Google Fonts are
the clearest cases of awards won while contradicting him.

### Cited Findings

**The list and what each award rests on.**
- Rijksmuseum Collection Online: European Design Awards 2025 Gold — [EDA](https://awards.europeandesign.org/winner/261930); Webby 2025 Best User Interface per the catalogue's listing (`award_winning_layered_sites.md`).
- Pentagram Archive: Webby 2026 Winner, Best User Experience — [Webby](https://winners.webbyawards.com/2026/websites-and-mobile-sites/features-design/best-user-experience/363516/pentagram-archive).
- National Gallery Imaginarium: Webby 2026 Winner, Cultural Institutions — [Webby](https://winners.webbyawards.com/2026/websites-and-mobile-sites/general-desktop-mobile-sites/cultural-institutions/380455/national-gallery-imaginarium); EDA 2026 Silver — [EDA](https://awards.europeandesign.org/winner/264247). The app itself lives at imaginarium.nationalgallery.org.uk (linked as "Launch the experience" from the [Gallery's page](https://nationalgallery.org.uk/visiting/virtual-gallery/national-gallery-imaginarium)).
- Oculi Mundi: EDA 2024 Bronze — [EDA](https://awards.europeandesign.org/winner/260409); Webby 2026 listing (honoree per catalogue) — [Webby](https://winners.webbyawards.com/2026/websites-and-mobile-sites/general-desktop-mobile-sites/cultural-institutions/362770/oculi-mundi), whose "View the work" link gave the address.
- The Book of HOV (Brooklyn Public Library, Linked by Air): Webby 2024 Cultural Institutions — [Webby](https://winners.webbyawards.com/2024/websites-and-mobile-sites/general-desktop-mobile-sites/cultural-institutions/289534/the-book-of-hov).
- Mouthful of Dust (State Library Victoria): Good Design Award 2025 per the catalogue; site found via [SLV](https://mouthfulofdust.slv.vic.gov.au/).
- Google Fonts redesign: Webby 2024 Best User Interface — [Webby](https://winners.webbyawards.com/2024/websites-and-mobile-sites/features-design/best-user-interface/280800/google-fonts-redesign); also Best Visual Design, Function — [Webby](https://winners.webbyawards.com/2024/websites-and-mobile-sites/features-design/best-visual-design-function/280800/google-fonts-redesign).
- Spotify Web Player: Webby 2024 Best User Experience, jury and People's Voice (catalogue, from the [Webby category listing](https://winners.webbyawards.com/winners/websites-and-mobile-sites/features-design/best-user-experience?years=1)).
- Nordiska museet (Bazooka): Webby 2025 Cultural Institutions — [Webby](https://winners.webbyawards.com/2025/websites-and-mobile-sites/general-desktop-mobile-sites/cultural-institutions/324196/nordiska-museet).
- Lando Norris: Awwwards Site of the Year 2025 (catalogue, from the [Awwwards annual winners](https://www.awwwards.com/annual-awards/winners) page). The inner page available was the Terms page: it shows the reading palette, not a content page.
- Dropbox Brand: Webby 2025 Best User Experience (catalogue). Only the first screen; its colour guide address returned 404.
- Police Scorecard: Webby 2024 People's Voice, Best Navigation/Structure (catalogue, [Webby listing](https://winners.webbyawards.com/winners/websites-and-mobile-sites/features-design/best-navigationstructure?years=0)).
- 197 Historias Ilustradas: Awwwards Site of the Day 20 Nov 2026 + Developer Award (catalogue). Only its intro screen (one typed sentence on white) was available, from an earlier shot; it counts for little.
- The Pudding: Online Journalism Awards 2023, Excellence in Visual Digital Storytelling, Small Newsroom, winner (read on the entry page) — [ONA](https://awards.journalists.org/entries/the-puddings-portfolio/). A journalism award, not a web-design award.
- Attempted and not pictured: Igloo Inc (Awwwards Site of the Year 2024 — [Awwwards](https://www.awwwards.com/annual-awards-2024/site-of-the-year); Webby 2026 — [Webby](https://winners.webbyawards.com/2026/websites-and-mobile-sites/features-design/best-visual-design-aesthetic/361001/igloo-inc)): its WebGL never got past the loader in the headless browser. SMK Open (Webby 2021 Best Navigation/Structure winner — [Webby](https://winners.webbyawards.com/2021/websites-and-mobile-sites/features-design/best-navigationstructure/166785/smk-open)): blank dark page after the cookie refusal, a 502 on one artwork. National Gallery of Art (Webby 2026 People's Voice) and FOLLOW.ART (Webby 2026 Best Visual Design, Function): the network answered 403; left alone.
- Comparisons, no award confirmed: Ink & Switch (named by the client), Public Domain Review, Stripe Press (screens from this evening's earlier pass, `measured_from_winners_code.md`), and the client's lab in its three palettes.

**The table.** Ground = largest field (hex, share, OKLCH L). Second/third = next fields. Accent = strongest deliberate colour
(hex, chroma C, share of screen). Grey = lightness difference between the two largest fields (ΔL) and the 5th to 95th
percentile of L. Verdicts in the order 1 hierarchy, 2 colours create light together, 3 dark and light, 4 mutual embedding,
5 boundaries and hairlines, 6 linked pairs, 7 families, 8 variation, 9 intensity and clarity, 10 subdued brilliance,
11 depends on geometry. **P** present, **p** partly, **.** absent. Score = 2 per P, 1 per p (out of 22).

| Site (award, year) | Ground | 2nd / 3rd | Accent | Grey: ΔL top two; L p5-p95 | 1 2 3 4 5 6 7 8 9 10 11 | Score |
|---|---|---|---|---|---|---|
| Nordiska museet (Webby 2025) | aubergine #4B0A23 71% (L .28, C .097) | cream #FAF5EB 24% / dark red #651929 1% | vermilion #FB4529, C .22, 1.2% | .69; .28-.97 | p P P P p P P p P p P | 18 |
| Rijksmuseum (EDA Gold, Webby 2025) | inner: slate #41474E 69% (L .39); home is a painting | warm greys #58554E 6%, #6B6860 6% | orange #CC4C28, C .17, ~0.7% | .06 (slate to grey); .36-.75 inner, .19-.82 home | p P P p . p p P P P P | 16 |
| Spotify Web Player (Webby 2024) | #151313 53% (L .19) | album red #AB2439 10% / #3A0C12 10% | green #1ED45E, C .21, 0.2% | .30; .00-.63 | P P P p . p p P P p P | 16 |
| Lando Norris (Awwwards SOTY 2025) | off-white #FBFBF8 61% (L .99) | #EAE8E2 13% / dark hair #392F2A 6% | lime #D2FD0C, C .22, 0.5% | .06; .25-.99 | P p p p p . P p P P p | 14 |
| Oculi Mundi (EDA 2024) | home engraved paper #F2F1EF 98%; inner charcoal #1B1A1A 77-79% | map colours 3-6% each | map ochre #856B56 C .05; icons teal C .07, 0.1% | home .35, p5 .88; inner .05-.07 | p p p p . p p P p P P | 13 |
| Imaginarium (Webby, EDA 2026) | oxblood #2F1008 99% (L .22, C .054) | white type 0.4% | (host page: blue #3D5394 15%) | p5-p95 .18-.27 | . p p p . . P P p P P | 12 |
| The Book of HOV (Webby 2024) | home white #FFFFFF 78%; inner blue #0130A6 88% | blue 15% / pale blue 2% | #0130A6, C .19, 15-88% | .62 home, .38 inner | p . P p p p P . P . P | 12 |
| Police Scorecard (Webby PV 2024) | white #FCFCFC 47-80% | charcoal #474648 15-35% / red #B02525 13% | #B02525, C .18, 13% | .60; .39-1.0 | p . P p p . . . P p P | 10 |
| Google Fonts (Webby 2024) | white #F9FBFD 92% (L .99) | greys 2%, 2% | blue #105BD0, C .19, 1.3% | .16; .76-1.0 | . . p p p . P . p p P | 9 |
| Mouthful of Dust (Good Design 2025) | black #000000 82% | iron browns 5%, 5% | none | .09; .00-.33 | p . P . . . P P . p p | 9 |
| Pentagram Archive (Webby 2026) | black #000000 69-71% | project images; white type 10% | none in the interface | .97; .00-.97 | p . P . . . . p . P P | 8 |
| Dropbox Brand (Webby 2025) | pure white #FFFFFF 96% | pale blue #E9F1FF 2% | blue #0B68FE, C .24, 0.9% | .04; 1.0-1.0 | . . . . p . P . P . p | 6 |
| The Pudding (ONA 2023) | white #FEFEFE 72% | red #B72828 6% / grey 6% / green 5% / blue 5% | blue #4146F3, C .25, 5% | .48; .51-1.0 | p . p . . . . p P . p | 6 |
| 197 Historias (Awwwards SOTD 2026; intro only) | #FAFAFA 99% | grey type | none | p5-p95 .99-.99 | . . . . . . P . . . p | 3 |
| *Stripe Press (no award; comparison)* | book page ultramarine #1A3699 45% | lilac-greys 16%, 14%, 9% | #1A3699, C .16 | .08; .38-.65 | P P p P p P P P P p P | 19 |
| *Public Domain Review (comparison)* | white #FAFBFB 65% | warm dark #443F37 7%, stone #CAC8BA 7% | navy #154C70 0.6% | .61; .35-1.0 | p p P p P p p p p p P | 14 |
| *Ink & Switch (comparison)* | black 89% / white 82% | greys | none | .11 home; .00-.45 | . . P . . . P . . . p | 5 |
| *Lab door: Volume* | navy #263552 about 60% in three clusters (L .28-.38, C .05) | paper #F0EDE4 31% (+3%) | gold #C39F52, C .11, about 1% | .61; .27-.95 | p P P P p P P . p P P | 17 |
| *Lab door: Bound* | navy #22314A about 60% (L .26-.36) | paper #F5F3EB 31% | gold #C39F51, C .11, about 1% | .65; .26-.97 | p P P P p P P . p P P | 17 |
| *Lab door: Lapis* | warm sand #E7DECF 75% (+7%) (L .90, C .022, h 82) | lapis #314793 11% / #B3AA9E 4% | lapis, C .13, 11% | .48; .42-.94 | p P P p p p p . P P P | 15 |
| *Lab door: Wool* | sage #D2D3C6 45% (+7%, +3%) (L .86, C .018, h 110) | pale #EEEEE5 32% / olive #545933 11% | blue #41658A, C .11, about 1% | .08; .45-.96 | P p p p p p P . p P P | 13 |
| *Lab door: Tallit* | #F0EFE9 52% (L .95) | pure white 23% / dark #14171F 10% | blue #3153A4, C .14, about 1% | .05; .21-1.0 | p . p p p . p . P p P | 10 |
| *Lab door: Paper (today)* | #F9F7F3 86% (L .98) | #E4E2DE 7% / #C5C3C0 3% | blue #3B5D9D, C .11, about 1% | .06; .77-1.0 | . . . p p . p . p . P | 6 |

One line of evidence per verdict for every site is in `colour_judged.json` (`evidence`). The lab rows are its newer donor door
page (`/lab/design/door?for=donor&frame=1&pal=...`, all six palettes, full 1440 x 900 screen including the site's menu); an earlier
measure of the first-screen page gave the same picture (Bound 78/15, Tallit 73%, Paper 85%).

### Inferences
- The award winners' median score is 11 of 22 (corrected by the lead, 10 December 2026, from this file's own table and colour_judged.json: the fourteen scores are 3, 6, 6, 8, 9, 9, 10, 12, 12, 13, 14, 16, 16, 18; an earlier draft of this line said 9.5); the client's Volume and Bound score 17, Lapis 15, Wool 13, Stripe Press 19. On colour, by Alexander's
  measure, the prototype is already ahead of most winners. Awards are not judged on colour (Webby's seven criteria and Awwwards'
  design/usability/creativity/content split, `award_winning_layered_sites.md` section 2), so a winner is evidence of what juries
  tolerate in colour, not of what they reward.
- Scores track two things more than anything else: whether there is a real second colour field (not just a ground and a button),
  and whether real material (paintings, maps, photographs, album art) supplies the colour. Rijksmuseum, Oculi Mundi, Spotify and
  Stripe Press borrow their best properties from the works they show.

### Gaps
- Igloo Inc, SMK Open, National Gallery of Art and FOLLOW.ART were not pictured (WebGL loader, blank page, 403, 403).
- Historias, Dropbox and Mouthful of Dust are thinly seen (an intro, one screen, a loading/title screen).
- Rijksmuseum's 2025 Webby, Spotify's, Dropbox's, Police Scorecard's, Lando Norris's and Mouthful of Dust's awards rest on the
  catalogue's reading of the award listings, not re-read by me tonight.
- Phone widths, dark mode and hover states were not measured.

## 2. Which winners bear the properties out, and which win while contradicting them

### Takeaway
The five that bear his colour properties out most fully do it by one move each: a deep coloured ground with a small vivid partner
of the same warmth (Nordiska), letting the works be the colour and keeping the frame quiet (Rijksmuseum, Oculi Mundi), a colour
field taken from the content with a complementary action on it (Spotify), and one hue carried into the neutrals (Lando Norris).
The ones that contradict him (Dropbox, The Pudding, Google Fonts, Book of HOV) win for typography, structure, content or
boldness; their colour is a white ground with saturated accents, which is exactly what he calls garish or lifeless.

### Cited Findings (all from my screenshots and measures; property numbers as in the table)
1. **Nordiska museet** (18). The aubergine ground (L 0.28, C 0.097, h 3) and vermilion (C 0.22, h 32) are a close warm pair, the
   "refined" kind he describes rather than complements (property 2), and vermilion appears in both the aubergine and the cream
   fields: logo, outlined Tickets button, the short rule under every title (4, 6, 11). The two fields differ by ΔL 0.69, so the
   page holds in greyscale (3). Every colour is from one red family plus a warm cream h 84 (7). Where it departs: the large field is
   the deep saturated one, the inverse of his "large areas of light clear colour, small deep ones" (10), and there is no middle field
   between 71% and 1% (1). Its exhibitions page flips to cream 93% with black type and loses most of this.
2. **Rijksmuseum Collection Online** (16). The interface is a cool slate (h 251, C 0.014) and warm greys (h 73 to 89) that echo the
   paintings' browns; the only saturated colour is one orange (#CC4C28, C 0.17), on the ticket button and the "+" tab, roughly
   complementary to the slate (2, 9, 10, 11). The paintings carry the variation the flat fields lack (local L sd 0.021 on the home
   screen, close to the plates' median 0.026) (8). Weak: no hairlines, and the slate takes 69% with nothing between it and 6%.
3. **Spotify Web Player** (16). The only winner whose area shares step like his tables: 53, 10, 10, 8, 7, 7 on the album page
   (ratios 0.2 then near 1, home 49/17/7/7/6). The album header takes its red from the cover art and fades into the near-black
   ground (4); on it the small vivid green play button (C 0.21, 0.2%) is a complementary partner, with the paler partner small (2).
   Spoiled by a saturated purple-pink sign-up strip along the bottom (C 0.14, 6.5%) that belongs to no pot (7, 10).
4. **Lando Norris** (14). A large calm off-white, a grey field of contour shapes, the portrait's skin and hair tones in graded
   steps (61, 13, 6, 6, 5, 5), and one lime (C 0.22, 0.5%). On the dark pages the ground is an olive (h 123) whose every neutral
   leans toward the lime's own hue (h 117 to 123): the clearest "families" in the set (7). Weak: the contour texture is drawn, not
   real (8), and the lime marks the shop rather than the main centre (11).
5. **Oculi Mundi** (13). The home ground is an engraving (L 0.96 with ink lines running through the paper: mutual embedding in
   the most literal way, and the highest local variation of any light ground measured, 0.010). The collection pages are charcoal
   with the maps' aged ochres, reds and greens glowing on a globe at the centre (2, 10, 11). Weak: home and inner are opposite
   extremes (all light, p5 0.88; mostly dark), and there are no boundaries.

**Award winners that contradict the properties.**
- **Dropbox Brand** (6): 96% pure #FFFFFF (both L percentiles 1.0, so no dark-light pattern at all) with a full-chroma blue
  (C 0.24) headline. Its one Alexander feature is the pale-blue grid of hairlines in the accent's own hue (his law of unity, 5).
- **The Pudding** (6): white plus red, green and blue blocks of 5 to 6% each (C 0.18 to 0.25), three hue families side by side;
  his "crude primaries" and "equal areas" failures together. It won for visual storytelling.
- **Google Fonts** (9): 92% near-white (L 0.99), a stock framework blue (C 0.19) at 1%; greyscale is a pale wash with dark specks
  (his description of absence for property 3). Redeemed by families (every grey leans blue, h 241 to 257) and by geometry (blue only
  on the active control).
- **The Book of HOV** (12): a full-chroma ultramarine (C 0.19) over 88% of the inner screens: strong families, clarity and
  geometry, but the reverse of subdued brilliance. It shows that one intense hue can carry a celebrated site; Alexander would call
  the field crude at that area.
- **Pentagram Archive** (8): 70% pure black and no interface colour at all; all colour is in the 2,000 project images. It honours
  "colour depends on geometry" in the strictest sense (colour only on the centres) and ignores the rest.

### Inferences
- What the contradictions tell us: juries reward a strong single idea (a blue, a black, a grid, three primaries) and legibility.
  None of the winners shows the many-step hierarchy, linked pairs or hairlines that his plates show. Colour on award-winning sites
  is mostly brand identity, not the "inner light" he is after; the two do not compete on the same ground.
- The comparison set matters: Stripe Press, with no award I could confirm, scores 19, higher than any winner, because each book
  page takes its whole palette from a painting and steps it like a plate (45, 16, 14, 9, 7, 4). Its fault is his commonest one:
  too narrow a range of tones (L p5 to p95 only 0.38 to 0.65).

### Gaps
- One screen per page: a site's colour can change with scroll (Nordiska's cream sections, Rijksmuseum's dark object page below the
  painting), and I measured only what the first screen shows plus one inner page.

## 3. Common and rare properties, and where the web differs in kind from his examples

### Takeaway
Among the 14 winners, the common properties are colour on the structure (geometry 9 present, 5 partly), clarity of the accent (8
present), families (8 present) and dark-light contrast (7 present). Rare: boundaries and hairlines (none present), linked pairs
(1), mutual embedding (1), hierarchy (2), colours creating light together (3). The web differs from his plates in kind on three
measures: the ground is larger, it is almost never a mid-tone, and it is flat.

### Cited Findings (counts over the 14 winners: present / partly / absent)
- Hierarchy 2 / 8 / 4. Colours create light 3 / 3 / 8. Dark and light 7 / 5 / 2. Mutual embedding 1 / 8 / 5. Boundaries 0 / 6 / 8.
  Linked pairs 1 / 4 / 9. Families 8 / 3 / 3. Variation 5 / 4 / 5 (all five through photographs or engravings, none through the
  interface). Intensity and clarity 8 / 3 / 3. Subdued brilliance 5 / 5 / 4. Geometry 9 / 5 / 0.
- **Ground share.** Across the winners' 26 non-photographic page measures the largest field is 47% (Police department page) to 99%
  (Imaginarium, Historias), median about 80%. His plates: largest area 34 / 50 / 77% (10th / median / 90th percentile; plates file,
  section 3), and his own table says 50 to 75%. A typical winner's ground is above his 90th percentile. Only Spotify (49 to 53%)
  and the Police department page (47%) fall in his range.
- **Second field.** In his plates the second area is 13 / 25 / 37% and each step is a little under 2 to 1. Among the winners the
  second field is usually 2 to 15% and the first step 5 to 40 to 1; the middle of the hierarchy is missing. Spotify is the exception.
- **Ground lightness.** His 120 plates: mid-tone ground 64%, dark 19%, light 17%, white in 2 of 120. The winners: near-white
  grounds (L above 0.95) in Google Fonts, Dropbox, Police Scorecard, Historias, The Pudding, Oculi home, Lando home, Nordiska
  exhibitions, Book of HOV home; near-black or very dark (L below 0.3) in Pentagram, Mouthful of Dust, Spotify, Oculi inner,
  Imaginarium, Lando terms, Nordiska home. Only Rijksmuseum's slate (L 0.39) and HOV's blue (L 0.38) approach mid-tone. **No winner
  has a mid-tone ground**; pure #FFFFFF or #000000 covers more than half the screen on six of them.
- **Chroma.** Plates: area-weighted mean C 0.041 / 0.065 / 0.110, the strongest colour C 0.07 / 0.13 / 0.20 on 5 / 10 / 19% of
  the area. Winners: mean C 0.000 to 0.054 on 12 of the 14 (median about 0.01); the exceptions are Nordiska (0.08 to 0.09) and
  HOV's inner page (0.175). Accents are as strong as or stronger than his (C 0.17 to 0.25) but take 0.2 to 1.3% of the area,
  a tenth of his typical share. So the web is greyer in its fields and sharper in its points than his plates.
- **Variation.** Plates: local L variation inside the main fields 0.017 / 0.026 / 0.046, and no praised ground is flat. Winners'
  interface grounds: 0.000 (flat CSS) on every site; only where the ground is a picture (Rijksmuseum home 0.021, Oculi home 0.010,
  Imaginarium's dimmed room 0.005) does it rise.
- **Hue.** His grounds are red, near-neutral or ochre in most plates; blue is usually the small partner of a warm field (plates file,
  section 3). The winners' accents are blue in five (Google Fonts, Dropbox, HOV, Pudding, the lab's Tallit and Paper too), and the
  neutrals often lean blue. Nordiska (aubergine and vermilion) and Rijksmuseum (warm greys, orange) are the two that keep his warm
  field with a cool or warm partner.

### Inferences
- The web's habit is a two-step page: a huge flat neutral ground and a pinpoint brand colour. It satisfies legibility and
  "clarity" and fails hierarchy, pairs and embedding. Alexander's plates are three-to-six-step, mid-tone, varied and warm.
- Part of the difference is the medium: a screen needs text contrast of 4.5 to 7:1 against its reading ground, which pushes the
  reading field toward very light or very dark. But nothing in the medium forbids a mid-tone frame around a light reading sheet,
  a second field of 15 to 30%, or a tinted rather than pure ground; the winners simply do not do it.

### Gaps
- Counts of "present" are my judgement from one screen each; a second rater was not available.

## 4. What this means for the lectures site

### Takeaway
Rules that both Alexander and the winners support can be set now; three choices remain where the two point different ways and
the client must decide.

### Cited Findings
Rules, each supported by his properties and by at least one winner (the winner named):
1. **Keep colour on the structure only**: the brightest colour goes on the one thing that matters on each screen (the playing
   moment, the chosen subject, the main action). Property 11; Spotify's play button, Google Fonts' active control, Nordiska's
   heading rule, Rijksmuseum's ticket button. Bound already does this with gold.
2. **One accent, clear and strong, small in area**: chroma 0.12 to 0.20, about 0.5 to 2% of a screen. Property 9; every winner
   that scored well. Keep it off large fills.
3. **Give the accent a partner, not a white**: it should sit on a coloured field of the opposite or a close warm hue (gold on navy,
   vermilion on aubergine, green on red), not on #FFFFFF. Property 2; Nordiska, Spotify, Rijksmuseum.
4. **Make every neutral lean toward the main hue** (near-neutrals at C 0.006 to 0.02, hue within about 25 degrees of the ground's
   or the accent's). Property 7; Lando Norris's olive pages, Google Fonts' blue greys, Nordiska's warm cream.
5. **No pure #FFFFFF or #000000 in large areas**: the reading sheet below L 0.97 with a trace of hue, the darkest ink and grounds
   not black. Property 10 and his "too dazzling" white; the better-scoring winners (Nordiska cream #FAF5EB, Lando #FBFBF8,
   Rijksmuseum slate) avoid them, the weakest (Dropbox, Pentagram, Ink & Switch) do not.
6. **Two large fields that differ by at least L 0.3**, so the screen holds in greyscale: a frame and a reading sheet. Property 3;
   Nordiska (ΔL 0.69), Spotify, Police Scorecard. Today's Paper (ΔL 0.06) and Tallit (0.05) fail this; Bound passes (0.64).
7. **Let the material bring the colour and the variation**: Hebrew page scans, manuscript images, the speaker's photographs, the
   source's own colour, rather than drawn textures. Property 8 and 11; Rijksmuseum, Oculi Mundi, Stripe Press, Spotify's album
   header. Bound's 3 px weave measured local L variation 0.002, the flatness of a CSS fill: it is decoration, not variation.
8. **Carry the accent into both fields in small amounts** (a gold rule on paper, a paper-coloured word on the cloth). Property 4;
   Nordiska's vermilion in both its aubergine and cream fields.
9. **Use hairlines in the accent's or the ground's own hue**, solid, not grey at partial opacity, and drop one if it looks
   hopeless. Property 5; Dropbox's pale-blue grid, Nordiska's orange outlines.
10. **One pot for the section colours**: if Archive, Explore and Workspace keep their own colours, match their L and C and give them
    the ground's undertone. Property 7; Lando, Nordiska.

**Where the client must choose between Alexander and the winners.**
- **Size of the ground.** His examples: 50 to 75% (median 50), a second field of a quarter. Winners: about 80%, second field under
  15%. Bound's old first screen was 78/15, web-like; on the new door page Volume and Bound reach about 60/34, inside his range, and Wool 55/32/11 is nearest his steps. To meet him, the first screen would need a real middle field of 15 to 30% (the
  reading sheet grown, or a third field such as a slate band), which makes the page busier than award-winning practice.
- **Mid-tone grounds.** Most of his plates sit on a mid-tone; no winner does. A mid-tone frame (L 0.45 to 0.65) with a light
  reading sheet would be closer to him and unlike any winner seen; it costs contrast for any text placed directly on the frame.
- **Strength of the large field.** Nordiska and HOV win with a large saturated field (C 0.10 to 0.19); Alexander wants the large
  fields subdued (his plates' mean C about 0.065) and the strong colour small. Bound's navy (C 0.049) is on his side; a bolder,
  more "branded" ground would be on the winners'.
- **Warm or blue.** His fields are mostly warm with blue as the small partner; the web's (and Bound's) are blue with a warm
  accent. Inverting Bound (a warm cloth with a small blue) would follow his plates; keeping it follows the web and the tallit idea.

**The six lab palettes against both yardsticks** (the plates file's ranges: grounds mostly mid-tone, areas stepping about 50, 25,
12, about a tenth strong colour, usually a warm field with blue as the small partner):
- **Lapis** is the only palette built on his usual scheme: a warm sand field (h 82) with lapis (C 0.13) on 11% of the screen, the
  plates' typical share for the strongest colour. Its ground is too large (82%) and light (L 0.90), not mid-tone.
- **Wool** comes closest to his steps (55, 32, 11, 1) and has the most unified pot (every neutral h 108 to 117), but its two big
  fields differ by only L 0.08 and nothing is truly dark (p5 0.45): it would fail his greyscale test unless the olive bar grows.
- **Volume and Bound** score highest (17) on pairs, dark-light and embedding, but they are blue fields with a warm accent, the
  web's habit inverted from his, and their navy is dark (L 0.26 to 0.38), not mid-tone.
- **Tallit and Paper** look like the award-winning white-ground pages and score like them (10 and 6).
- No palette has a mid-tone ground or field variation (every local L sd 0.000 to 0.002). Those are the two properties where his
  plates and every lab palette differ most.

### Inferences
- The client's stated audience for the first screen is a donor who should be impressed by production value. The winners show
  that a single confident colour idea reads as "high production" to juries; Alexander's properties are about whether the colour
  lives. Bound already satisfies both reasonably; the cheapest gains are rules 5, 7 and 9 (sheet off pure-lamp white, the weave
  replaced by real material, a solid hairline), as `alexander_colour.md` 2.4 already proposed.

### Gaps
- No winner was seen with Hebrew text, audio transcripts or a long reading page in colour; rules for the reading screen rest more
  on his plates than on winners.

## 5. Limits

### Takeaway
These are measures of one moment of one screen size, of light, against his pigment reproduced in print.

### Cited Findings
- A screenshot is one 1440 x 900 moment after about 6 seconds: animation, scroll, hover, dark mode and phone layout change area
  shares, often a lot (Nordiska's cream sections, Rijksmuseum's dark object page under the painting).
- Screen colour is emitted light; his plates are pigment, photographed, printed and scanned (with casts noted in the plates file).
  The plates' chroma is a floor; a screen's white is a lamp. Comparisons of order and proportion are robust; of exact chroma, weak.
- Clustering splits gradients and photographs into several clusters and merges small accents into neighbours; small accents were
  measured separately by hue. "Text" is often under 1% and was judged by eye, not by the clusters.
- Five screenshots include residue: Imaginarium's cookie bar (cropped off before measuring), the National Gallery host page's survey
  box, Mouthful of Dust's loading screen, Lando's Terms page standing in for a content page, Historias' intro.
- The verdicts are one rater's judgement on the eleven properties, checked against the numbers; Alexander himself says measurement
  checks colour and does not choose it (`alexander_colour.md` 2.3).

### Inferences
- The finding least likely to change with more screens: winners' grounds are larger, flatter and further from mid-tone than his
  examples, and their accents smaller and sharper.

### Gaps
- No second rater; no phone-width measures; Igloo Inc and SMK Open not seen.
