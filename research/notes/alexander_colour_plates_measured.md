# Alexander's colour plates, measured

Deeper pass for the design lab (lab/design/), 10 December 2026. Companion to `alexander_colour.md` (what Alexander SAYS about
colour; its Part 4 is a plate guide by property). This file is what the colour in his own pictures measurably IS, and what that
means for the lectures site. No photograph or crop is in the repository: numbers, hex values and my own descriptions only. The page
renders, crops and machine-readable results stay in the scratch folder (`plates/measured.json`, one record per plate, and
`plates/palettes.json`). "I measured" and "I infer" mark what is mine; Alexander's own words are quoted rarely, under 15 words,
with the printed page.

## 1. How it was measured, and the limits

**Finding the colour pages.** All four PDFs (2,243 pages) were rendered at 30 dpi and each page scored for the share of clearly
coloured pixels (OKLCH chroma above 0.06). 582 pages pass a 3 percent threshold: Book 1, 69; Book 2, 121; Book 3, 252; Book 4,
140 (`plates/colour_pages.json`). Book 3 is the most coloured volume, because it shows his own buildings.

**What was measured.** 146 pictures on 101 pages, of which 120 are used for the statistics below:
- **P, 69 plates**: every colour picture in Book 4 chapter 7 "Color and Inner Light" (PDF file pages 178 to 249; printed page =
  file page minus 20), each one shown as an example of a colour property or of inner light.
- **B, 51 plates**: Alexander's own built and painted work, mostly Book 3 chapters 18 and 19 (file 595 to 652; printed = file
  minus 14), plus ten more from Book 3 found by the scan (Martinez and Sala houses, Eishin, Julian Street Inn, Rosa-Cometa).
- **L, 24 plates** (reported separately, not pooled): other pictures he presents as having life (carpets in Book 1, West Dean and
  carpets in Book 2, a few late Book 4 pictures).
- **N, 2 plates** he sets beside a strong one as lacking inner light (file p182 and p183): too few for statistics; described only.
- **Excluded**: black and white reproductions (the "pure inner light" leaves and baptistery, file 257 to 259, mean chroma 0.011),
  the Fra Angelico colour-and-grey pair (file 208, one picture shown twice), small pictures under about 3.4 square inches, and
  scans plainly washed out or flared (Book 3 file 656, 625).

**I looked at all 146 crops myself** in contact sheets (five sheets, 12 to 49 crops each) and checked the automatic boxes by eye;
the descriptions in section 2 are mine, from the picture and its caption.

**Method per picture.** Page rendered at 110 dpi. The picture is found as the part of the page that is not paper (10-pixel blocks
more than 55 percent non-paper, closed and opened; each connected block one picture). Then, in OKLab: blur 1.2 px and halve the
size to remove the printing screen; k-means with 9 clusters; clusters closer than 0.045 merged. For each colour: hex, share of area,
L, C, h, the spread of L and of hue inside it, and how much of it lies in thin structures (removed by a 5 by 5 opening, i.e. bands
narrower than about 2 mm printed). Because the clustering splits one big field into its lighter and darker parts, the clusters are
then grouped into **areas** (same hue within 30 degrees or both near-neutral, and lightness within 0.16): the areas are what a
person would name as "the red", "the cream". Hierarchy is measured on areas. Per picture: lightness percentiles and the share dark
(L under 0.45), middle and light (over 0.72); area-weighted mean chroma, 95th percentile, share with chroma at least 0.12; hue
families (chromatic colours of 2 percent or more chained within 30 degrees) and pairs of families 140 degrees or more apart; local
variation of L in 7 by 7 windows inside the three largest fields. The lab's screens were measured with the same code.

**Limits, plainly.**
- These are scans of printed reproductions of photographs. The absolute colour is the printer's and the scanner's, not the
  carpet's or the wall's. Several Book 3 scans have a strong warm or magenta cast (the Eishin columns, West Dean, a roof on file
  610), which pushes measured hues toward red. Ink on paper cannot reach a screen's chroma, so the plates' chroma is a floor.
- The pictures are 2 to 9 inches and JPEG-compressed inside the PDF. Nine clusters cannot hold a miniature's every colour: a 1
  percent blue cross on the Martinez floor disappears into its neighbours. Small strong colours are therefore under-counted.
- The "thin structure" share is the weakest measure: in a photograph texture and grain also count as thin. It separates pictures
  from the lab's flat screens; it does not by itself prove hairlines.
- What is robust: the order and rough proportions of areas, where the lightness mass sits, how much of the area is muted versus
  intense, the hue of the ground and of the strongest colour. What is weak: exact hex values, exact chroma, the thin share.
- Printed page numbers are file page minus 20 (Book 4) and minus 14 (Book 3), as the colour notes established; for pages outside
  those chapters I assume the same offset, so treat them as approximate.

## 2. The plates

A selection of 50 of the 146 measured (all are in `measured.json`). Group P/B/L/N as above. "Areas" are the five largest, with
percent of the picture. Cm = area-weighted mean chroma (OKLCH). Ground = the largest area's lightness class (light above L 0.75,
dark below 0.42, else mid). File page first, printed page in brackets.

| Book, file (printed) | What it shows (my description) | His point there | Areas, % | Cm | Ground |
|---|---|---|---|---|---|
| B4 181 (161) | Drepung monastery wall: ochre-yellow plaster, red band, dark window and balcony | dazzling inner light in painted walls | #311D1C 31, #D5A35D 30, #AD4D38 26, #602F2B 9, #DED0BB 3 | 0.086 | dark |
| B4 183 (163) | 13th-c. tilework: cobalt and black interlace, gold flecks | strong, beside a weak one | #1F1A1C 36, #2A306F 29, #5C4F4F 16, #A19C96 12, #575E8F 7 | 0.053 | dark |
| B4 185 (165) | Insular gospel page (Imago hominis): yellow field, red and orange frame | brilliant yet calm | #D6C675 84, #CA7D34 12, #A8391E 5 | 0.110 | light |
| B4 187 (167) | Turkish prayer carpet, red field, cream knot, red and blue border | inner light | #B33D2D 78, #5C2824 13, #D09072 6, #DFD3C4 3 | 0.139 | mid |
| B4 188 (168) | Shah-Nama of Muhammad Juki, Herat 1440: pale ground, horsemen | bright intense inner light | #CCC2B8 73, #8DA8C6 9, #CBB995 8, #8C7268 8, #4A4245 3 | 0.029 | light |
| B4 189 (169) | Bonnard, The Terrace at Vernon: dark greens, blue | inner light in intense darkness | #484745 81, #406799 8, #8094AB 5, #BB9E6D 4, #D7D1C3 3 | 0.032 | dark |
| B4 190 (170) | Painted room from Nieblum, Föhr: dark red-brown panelling | somber and beautiful | #6A3331 47, #2E1D1F 42, #A86C62 8, #D4C0BC 3 | 0.058 | dark |
| B4 194 (174) | Inca feather textile | hierarchy (his 70:25:5) | #DA3C28 67, #4C4F70 16, #E6E1D7 10, #423841 8 | 0.146 | mid |
| B4 195 (175) | Japanese kimono, red with pale roundels | hierarchy (his 75:19:4:1) | #B32C25 65, #E3DDD3 18, #D18E7B 11, #241716 3, #542621 2 | 0.129 | mid |
| B4 196 (176) | Matisse, Arab Coffee House | hierarchy (his green 66, white 23) | #7FAC98 59, #C29651 18, #C0C2A5 18, #896F4B 3, #343B34 2 | 0.064 | mid |
| B4 197 (177) | Persian miniature, Triumphal Entry of Timur | hierarchy of eight colours | #CBBBA9 60, #D36639 17, #857770 14, #4E3736 5, #5379A3 4 | 0.056 | light |
| B4 198 (178) | St Gall Psalter: red-brown arcade, pale violet, gold | hierarchy (his red 75, violet 20) | #A25C4F 60, #D2C7BD 30, #C49C89 9 | 0.069 | mid |
| B4 199 (179) | Sircali tiles: dark and light blue, dusky buff | colours create light together | #525864 53, #426D9B 24, #9B978E 20, #D7D3C9 2 | 0.043 | mid |
| B4 201 (181) | Anatolian keyhole carpet | turquoise and red reverberating | #AE473E 68, #7B6368 21, #5F3334 8, #E0D8CE 4 | 0.108 | mid |
| B4 202 (182) | Shrine of Imam Reza, Meshed | golden mosaic and purple sky | #906257 33, #A599A4 26, #787C9A 18, #38241F 12, #59352F 7 | 0.047 | mid |
| B4 204 (184) | Mayan wall: green, red shutters, purple base | green activated by a little purple | #769E5B 69, #B53E1B 10, #DEDCCB 7, #946C78 6, #4A4A22 4 | 0.100 | mid |
| B4 206 (186) | Persian lion eating a bull, snowy ground | light of black, blue, white, brown | #C8C0BA 51, #5A85B0 24, #815841 8, #957B70 7, #1D1D1A 5 | 0.042 | light |
| B4 207 (187) | Navajo blanket c.1880 | contrast of dark and light | #5E2E2E 44, #CEC1B5 42, #A45E54 15 | 0.056 | dark |
| B4 210 (190) | Ladik prayer rug, 18th c. | dark-light contrast makes colours glow | #BD5A41 78, #DFAB75 11, #5D1F22 6, #E4D9C9 5 | 0.123 | mid |
| B4 213 (193) | Persian garden carpet | mutual embedding | #5A4F4B 48, #9B725D 28, #202630 13, #69312F 8, #DFDBCF 4 | 0.043 | mid |
| B4 215 (195) | Bonnard, Dining Room on the Garden | mutual embedding | #C07263 42, #7B382D 24, #D37C35 13, #715B4C 10, #535F91 6 | 0.098 | mid |
| B4 219 (199) | San Miniato al Monte, Florence | linked colour pairs | #BAB5B6 36, #674D4D 18, #5B92C4 16, #966E66 13, #A68882 12 | 0.045 | light |
| B4 220 (200) | Indian miniature: night blue, white pavilion, red doors | colour pairs work very well | #B24B3D 39, #2F2E40 24, #47557C 14, #D9CDC0 10, #C49F90 9 | 0.081 | mid |
| B4 221 (201) | Gawhar Shad tile mosaic | boundaries and hairlines | #302524 33, #413B67 31, #CA9058 16, #D7CAB7 8, #827F8F 6 | 0.058 | dark |
| B4 223 (203) | Ushak carpet, 16th c. | brilliance created by the hairlines | #D59462 43, #A74330 38, #68302D 8, #41292B 6, #E4DFD3 5 | 0.108 | mid |
| B4 227 (207) | Book of Durrow carpet page | families of colour | #C0A172 54, #A16646 26, #D3C9B4 11, #3E2C29 5, #624435 4 | 0.072 | mid |
| B4 228 (208) | Giotto, Flight into Egypt, detail | family resemblance | #827A6D 52, #C7BC8F 30, #9F8851 8, #5F8FAD 7, #553A2E 4 | 0.047 | mid |
| B4 235 (215) | Shaker boxes, orange and yellow, on a dark teal chest | clarity of individual colour | #1F2A28 70, #C56328 18, #E4BC46 6, #6D321A 4, #48819E 2 | 0.055 | dark |
| B4 240 (220) | 9th-c. fresco room, Abbey Gateway, Lorsch | subdued brilliance | #DAC7BA 42, #B18D7D 33, #795643 16, #38342E 8 | 0.039 | light |
| B4 241 (221) | Mountains and Streams, Bihbahan 1398 | subdued brilliance | #C7B094 35, #D7CEC3 21, #784B35 18, #BA7846 8, #38527F 6 | 0.052 | light |
| B4 242 (222) | Piero, Solomon receiving the Queen of Sheba | subdued brilliance | #BC8D57 52, #833428 23, #413930 20, #E3D6B4 5 | 0.084 | mid |
| B4 243 (223) | Mosaic tile panel, Darb-i-Kushk, Isfahan | subdued brilliance | #2B221F 42, #CF7838 37, #3D5648 10, #70422E 6, #E1DBCA 3 | 0.071 | dark |
| B4 247 (227) | Van Gogh, The Sower | colour depends on geometry | #322C2C 46, #B79045 37, #6F5548 8, #616684 6, #E1D9CD 3 | 0.055 | dark |
| B4 248 (228) | Anatolian Yuruk carpet | geometry as the field for colour | #BB7860 74, #D8C4B0 14, #877170 12 | 0.079 | mid |
| B3 607 (593) | Finished Martinez terrazzo floor | his 57:40:3 | #A06A4F 69, #D6B790 30, #F8F6F2 1 | 0.075 | mid |
| B3 613 (599) | Green and red Seljuk-pattern tile panel, his workshop | all fifteen properties present | #5D695C 59, #E3CBA4 22, #B0A28B 10, #263127 5, #E96356 5 | 0.043 | mid |
| B3 614 (600) | Star tiles, red, yellow, blue on grey-black | workshop tiles | #443736 58, #716C65 18, #783834 15, #A89384 5, #E4CDB1 4 | 0.035 | dark |
| B3 617 (603) | Bird of blue tile fragments in red plaster, Pasadena | ornament | #EA7E6F 47, #93412F 27, #35291C 9, #2E5870 9, #657F89 5 | 0.108 | mid |
| B3 618 (604) | Black flowers painted on a red wall, Linz Café | flowers on walls | #E63630 94, #501613 5, #FBF9F8 1 | 0.206 | mid |
| B3 633 (619) | Martinez house: grey-blue wall, white trim, dark roof, blue sky | colour from the configuration | #1D5382 37, #3C363D 22, #5688B5 13, #806659 11, #A88E78 9 | 0.064 | mid |
| B3 635 (621) | Hand-painted interior, Linz Café | colour unfolding | #3B2D28 26, #E4DBAF 24, #7D5044 23, #78A474 11, #7A7459 10 | 0.060 | dark |
| B3 637 (623) | Fireplace in the hand-painted kitchen | colour unfolding | #C6875C 39, #EEDA9A 32, #362D23 20, #6C533F 9 | 0.079 | mid |
| B3 639 (625) | Potash and McCabe house: panelling, red bench, frieze | the carpenter's testimonial | #B68A54 58, #A94939 23, #FCF8D9 10, #FAD089 9 | 0.096 | mid |
| B3 641 (627) | Painted house, Guatemala, lime wash | intense hues | #E78F57 63, #384A73 20, #3F3C33 11, #933C3B 7 | 0.109 | mid |
| B3 644 (630) | Children's bed alcoves, Sala house | unexpected colours that produce light | #481214 33, #181110 27, #AD222B 23, #2F94B4 6, #2F4776 5 | 0.090 | dark |
| B3 650 (636) | Cuernavaca street, painted by its people | autonomous colour | #93513B 60, #4F2224 14, #2B191B 11, #E2A05F 10, #F7E3C0 4 | 0.086 | mid |
| B1 179 | Chintamani velvet, 15th c. | alternating repetition | #803831 51, #DBB88C 43, #B67A61 6, #F9F4F0 1 | 0.088 | mid |
| B4 87 (67) | Sala house kitchen alcove, hand-painted red (L) | a fraction of the I visible? | #B74E35 82, #592821 14, #E0D2C1 4 | 0.130 | mid |
| B4 182 (162) | Patterned bedroom corridor, Monkton (N) | weak; no inner light | #AAA186 42, #695847 24, #A46B53 17, #DDD7C4 10, #392823 8 | 0.051 | mid |
| B4 183 (163) | 16th-c. tile panel, Mehmet Pasha mosque (N, my reading of the page) | weak | #847C85 67, #C1BCBE 27, #534A54 6 | 0.019 | mid |

Where his own area counts exist, my measurement agrees in order and roughly in amount: Inca 67:16:10 (his 70:25:5, with my blue
row merging his blue and yellow under dark violet-grey), kimono 65:18:11 (his 75:19:4:1), Coffee House 59:18:18 (his 66:23:9:2),
St Gall 60:30:9 (his 75:20:5), Martinez floor 69:30:1 (his 57:40:3). The tool gives the largest colour 5 to 15 points less than
his count where shading splits it, and more on the floor, where the pale veining of the terrazzo is read as red.

The two weak examples are telling, with only two cases: the Mehmet Pasha panel measures as a dense, low-chroma speckle (mean chroma
0.019, nearly all of it "thin"), no large field and no small intense one; the Monkton corridor has five areas of similar middling
weight (42, 24, 17, 10, 8) in one muddy brown-olive family. Neither has a clear first area with a small strong partner.

## 3. What inner light measures like in his own examples

Ranges below are 10th percentile / median / 90th percentile. P = Book 4 chapter 7 (69), B = his own work (51), L = other living
examples (24). P and B are close throughout; where they differ I say so.

**Hierarchy of areas.**
- Largest area: P 34 / 50 / 77 percent; B 34 / 53 / 74.
- Second area: 13 / 25 / 37 (P); 12 / 22 / 32 (B).
- Ratio of each area to the next: first step 1.1 / 1.9 / 6.1; second 1.1 / 1.8 / 4.8; third 1.2 / 1.8 / 4.0 (P). So the typical
  step is a little under 2, and steps of 4 to 6 happen but are the exception. B's first step is a little larger (median 2.2).
- Areas of 2 percent or more: 3 / 5 / 6. The smallest named area: 2 / 4 / 9 percent.
- I infer: a ground of about half, a second area of about a quarter, then three or four smaller areas, each roughly half the one
  before. That is his own table's shape (alexander_colour.md 1.2), now seen in 120 pictures rather than eight.

**Lightness.**
- Spread from 5th to 95th percentile of L: 0.37 / 0.49 / 0.60. Nine in ten praised plates span at least about a third of the scale (the narrowest, 0.18).
- Where the area sits: dark 5 / 21 / 60 percent, middle 19 / 46 / 74, light 5 / 18 / 51 (P). The median plate is mostly middle
  tones, with a fifth dark and a fifth light. Almost no plate is all light: only 4 of 69 have more than 60 percent light.
- Median L of the whole picture 0.38 / 0.57 / 0.72.

**Chroma.**
- Area-weighted mean chroma: P 0.041 / 0.065 / 0.110; B 0.043 / 0.069 / 0.108. The whole is subdued: on a screen, OKLCH
  chroma 0.065 is a clearly coloured but quiet surface, like a weathered ochre or a dusty teal.
- 95th percentile: 0.09 / 0.14 / 0.21. The strongest colour has chroma 0.07 / 0.13 / 0.20 and takes 5 / 10 / 19 percent of the area.
- Share with chroma 0.12 or more: 0.2 / 11 / 43 percent.
- So "subdued brilliance" measures as: the large fields at chroma about 0.05 to 0.08, a strong colour at about twice that on about
  a tenth of the area. Very few plates are near-neutral (mean chroma under 0.03: two in P, the pale Herat Shah-Nama page and the grey-green Leones garden).

**The ground (largest area).**
- Of the 120 P and B plates: **mid-tone ground 77 (64 percent), dark 23 (19 percent), light 20 (17 percent).** A white ground
  (L over 0.85 and chroma under 0.04) in **2**. A near-black ground (L under 0.30) in 13.
- Light grounds: median L 0.80, chroma 0.039 (buff, cream, pale plaster, not white). Mid grounds: median L 0.57, chroma 0.084.
  Dark grounds: median L 0.28, chroma 0.019 (warm near-blacks; the coloured darks are the reds of Nieblum and the Sala alcoves and
  the ultramarine of Gawhar Shad).
- Hue of the ground: red 41, near-neutral 39, orange-ochre 26, blue-cyan 8, green 6. Hue of the strongest colour: red 68,
  orange-ochre 32, blue-cyan 14, green 4. (The warm cast of some Book 3 scans inflates red a little; the pattern holds in Book 4
  alone: grounds near-neutral 28, red 21, ochre 14, green 4, blue 2 of 69; strongest colour red or orange in 58 of 69.) I infer: in his examples blue is usually the **small partner** that makes a warm field shine (Inca, kimono border,
  Bihbahan sky, Shaker boxes, Guatemala window, Sala bed), and a blue or violet ground is the exception (Gawhar Shad, Sircali,
  the Martinez sky).

**Hue families.** Chromatic colours chained within 30 degrees: P has one family in 37 plates, two in 20, three in 9, four in 3; B
similar. A pair of families roughly opposite (140 degrees or more) in 17 of 69 P plates and 14 of 51 B: almost always warm
(red-orange) against blue. Most plates are one warm family carried through its lights and darks, plus at most one partner.

**Boundaries.** The thin-structure share is 0.27 / 0.57 / 0.82 of the area in P (weak measure, see limits). Where hairlines are
the subject (Ushak, Gawhar Shad, Braque, the Linz Café bands), the colours that are mostly thin are a third colour: in the Ushak the
reds are 75 to 99 percent thin and the apricot field only 15 percent; in Gawhar Shad the pale outline and the gold are 59 and 88
percent thin while the near-black and ultramarine fields are about 20. So the measure does pick out the bands, as lines of a light
or bright third colour between two darker fields.

**Variation inside a field.** No praised ground is one flat colour. The largest area is made of 2 / 3 / 5 clusters spanning
0.09 / 0.15 / 0.24 in L. Inside one cluster L varies with standard deviation 0.015 / 0.021 / 0.027 and hue by 3 / 10 / 26 degrees.
Local variation of L in small windows inside the main fields: 0.017 / 0.026 / 0.046.

**Is the photograph's own light doing the work?** Partly. Buildings photographed in sun (Martinez, Guatemala) have a sky and a
shadow that are not the work's colour. Paintings, carpets, tiles and manuscripts (about two thirds of P) have no such light, and
their numbers are the same in shape. I would trust the carpets, tiles and manuscripts most for colour, the buildings for how a
room's colour sits in its setting.

## 4. Palettes for screens, built from the plates

Seven palettes, each from one plate or a small family. Roles: **ground** (the largest field), **sheet** (second ground, the reading
surface), **text**, **line** (boundary or hairline), **thread** (small, the most intense) and **now**. The measured colours are kept
except where legibility needs a change, and each change is listed. Contrast is the WCAG ratio. Body text needs 7:1, large text 4.5:1.
"Thread as text" is the thread darkened or lightened only as far as 4.5:1 for when it must carry words; the measured thread stays for
fills, rules and marks. OKLCH values are in `palettes.json`.

| Palette (ground kind) | Source (file page) | ground | sheet | text | line | thread | now | Contrasts | Changes |
|---|---|---|---|---|---|---|---|---|---|
| **Bihbahan page** (light) | B4 241, Mountains and Streams | #C7B094 | #D7CEC3 | #2C2823 | #784B35 | #BA7846 | #38527F | text/ground 7.0, text/sheet 9.4, line 3.5, now 3.8 | text #35312C darkened to #2C2823; thread as text #6F3700 |
| **Lorsch plaster** (light, quietest) | B4 240, Lorsch fresco room | #DAC7BA | #DED0C4 | #252623 | #795643 | #845E49 | #B18D7D | text 9.3 / 10.1, line 4.0, now 1.8 | none to text; thread as text #724D39 |
| **Ushak field** (mid) | B4 223, Ushak carpet; B4 201 family | #D59462 | #E4DFD3 | #271113 | #68302D | #AE3022 | #41292B | text/ground 7.0, text/sheet 13.4, line 4.0, now 5.2 | text #41292B darkened to #271113; thread as text #780500 |
| **Coffee House green** (mid) | B4 196, Matisse | #7FAC98 | #C0C2A5 | #121913 | #896F4B | #C29651 | #896F4B | text/ground 7.0, text/sheet 9.8, line 1.9 | text #343B34 darkened to #121913; thread as text #4E3300; long reading on the sheet |
| **Martinez floor** (mid) | B3 607 floor + B3 633 house | #A06A4F | #D6B790 | #000000 | #F0F3F4 | #1F639B | #1F639B | black on ground only 4.7; text/sheet 11.0; white line 4.0 | body text cannot reach 7:1 on this ground with any colour: body text only on the sheet, ground carries large text; blue never as text on the red |
| **Gawhar Shad night** (dark) | B4 221; B4 243 family | #413B67 (2nd #302524) | #D7CAB7 | #E1D4C1 | #D7CAB7 | #C4723B | #CCA46A | text/ground 7.0, on #302524 10.2, dark text on sheet 9.2, line 6.4, now 4.4 | pale text lightened #D7CAB7 to #E1D4C1; thread as text #EE9962 |
| **Sala alcove** (dark) | B3 644, Sala house bed alcoves | #481214 (2nd #181110) | #A8D0C9 | #A8D0C9 | #DD9453 | #2F94B4 | #DD9453 | text/ground 9.1, dark text on sheet 11.1, line 6.2, thread 4.4 | thread as text #3397B7 (barely moved) |

Notes on using them (my inferences):
- **A true mid-tone ground cannot carry body text.** For neutral colours, 7:1 with black needs relative luminance of at least 0.30
  (about OKLab L 0.67); 7:1 with white needs at most 0.10 (about L 0.46). So any ground between roughly L 0.47 and 0.67 can hold body
  text in no colour at all. Yet that is where Alexander's grounds most often sit (median L 0.57). The way through, which also
  follows his hierarchy, is: the mid-tone field is the ground and the frame; reading happens on a lighter sheet that is the second
  area (about a quarter of the screen). Coffee House (L 0.705) and Ushak (L 0.72) just manage 7:1 with near-black text.
- **Thread colours are fills, not text.** Every thread had to move a long way to become legible text on a light or mid ground (the
  ochre and red lose their hue when darkened to 4.5:1). In the plates the strong colour is a patch, a band, a flower, never writing.
  Use it as a filled mark, a rule, a tab, the "now" bar, with text beside it in the text colour.
- **Hairlines.** In the plates the line between two fields is usually lighter or brighter than both (Ushak's yellow and cream lines,
  Gawhar Shad's pale outlines, Martinez's white trim), not a darker grey rule. The Martinez and Gawhar Shad lines here are pale.

## 5. The lab's six palettes against the plates

Each was measured on a 1440 by 900 screenshot from the local copy of the site (`first-screen?o=A&pal=` volume, bound, tallit,
paper; `door?for=donor&frame=1&pal=` lapis, wool; the door page answered), with the same code as the plates. A screenshot is a
single view, with text included; the plate numbers are for pictures with no text. So read this as direction, not verdict.

| Palette | Largest area (share, L, C) | 2nd area | Mean chroma | L p5 / p50 / p95; dark / mid / light | Strongest colour (C, share) | Hue families |
|---|---|---|---|---|---|---|
| Volume | #293855 73%, L 0.34, C 0.054 | #EEEBE1 15% | 0.044 | 0.32 / 0.34 / 0.96; 77 / 5 / 18 | ground blue 0.054 | 1 (blue) |
| Bound | #25344D 73%, L 0.32, C 0.050 | #F4F2EA 14% | 0.041 | 0.30 / 0.33 / 0.97; 78 / 4 / 18 | ground blue 0.050 | 1 (blue) |
| Tallit | #EEEDE7 78%, L 0.95, C 0.007 | #FFFFFF 9% | 0.008 | 0.47 / 0.95 / 1.00; 5 / 4 / 92 | blue under 1% | 0 |
| Paper | #F5F3EE 88%, L 0.96, C 0.007 | #C9C8C5 4% | 0.008 | 0.60 / 0.97 / 1.00; 4 / 2 / 94 | blue under 1% | 0 |
| Lapis | #E5DDCE 80%, L 0.90, C 0.022 | #2F4693 10%, C 0.13 | 0.034 | 0.42 / 0.89 / 0.94; 11 / 5 / 85 | blue 0.13 on 10% | 1 (blue) |
| Wool | #D0D1C4 48%, L 0.86, C 0.017 | #EEEEE5 33% | 0.021 | 0.45 / 0.86 / 0.96; 10 / 6 / 85 | olive 0.057 on 10% | 1 (olive) |

Against the plates' ranges (P and B, 10th to 90th percentile):
- **Hierarchy.** The plates' largest area is 34 to 77 percent with a second of 12 to 37 and a step of about 2. Volume, Bound,
  Tallit, Paper and Lapis put 73 to 88 percent in the ground and then jump by 5 to 10 times to the second: ground plus one accent
  with nothing in between, the very absence the colour notes describe. **Wool** (48, 33, 10, 4, 3) is the only one inside the
  plates' range; Lapis comes next because its blue band takes a real tenth.
- **Lightness.** The plates' area sits mostly in the middle tones (median 46 percent mid). All six screens have almost no middle:
  2 to 6 percent. They are two-tone: Volume and Bound dark with light sheets, the rest light with dark text. This is the largest
  departure, and the one that most separates "a screen" from "his pictures".
- **Chroma.** Plates: mean 0.041 to 0.110, median 0.067. Paper and Tallit (0.008) sit far below the plates' lowest tenth; a page
  that grey is not found among his praised examples (the nearest are the black and white plates he uses for "pure" light, and the
  weak Mehmet Pasha panel at 0.019). Wool (0.021) and Lapis (0.034) are below the range; Volume (0.044) and Bound (0.041) are at
  its lower edge, but only because their whole ground is a quiet blue. The plates' strongest colour (median C 0.13 on 10 percent)
  is matched only by Lapis's blue (0.13 on 10 percent). Volume, Bound, Tallit and Paper have no colour above 0.06 on more than 1
  percent of the screen at this view; their gold, red and blue threads are there in the CSS (gold C 0.11, red 0.15) but take too
  little area to register.
- **Ground.** Plates: mid-tone 64 percent, dark 19, light 17; white 2 of 120. Light grounds L 0.80, chroma 0.04. Paper (L 0.97,
  C 0.007) and Tallit (L 0.95, C 0.008; the sheet pure white) are lighter and greyer than any light ground he praises. Lapis (L
  0.89, C 0.024) and Wool (L 0.86, C 0.018) are closer, still lighter. Volume and Bound (L 0.31 to 0.33) are mid-dark, within the
  plates' dark-to-mid range; but their hue is blue, which the plates use as a ground in only 8 of 120 cases, and their ground is
  where the plates would put the small partner.
- **Hue families.** Plates: usually one warm family plus one partner, often blue. The lab: one blue family (four palettes) or
  olive (Wool), and the warm partner is too small to count. Lapis has the plates' structure inverted: warm buff ground with a blue
  band, which is in fact close to the Bihbahan page and the Persian miniatures.
- **Variation.** Local L variation on the screens, 0.017 to 0.021, sits at the plates' 10th percentile, and that is mostly text
  edges; the grounds are single flat clusters (Bound's cloth gradient and weave register only faintly at this scale). Plates' grounds
  span 0.15 in L across 3 clusters.
- **Thin lines.** Screens 0.11 to 0.15 against the plates' 0.27 to 0.82: weak measure, but the direction is clear.

## 6. What this means for the lectures site

Rules a builder can follow and test with the same script on a screenshot (`m_scripts/measure.py` in the scratch folder: it reports
every number named here). Each rule says which plates it comes from.

1. **Hierarchy test.** On a full-screen screenshot, the largest colour area should take 35 to 75 percent, the second 12 to 37,
   and each further area about half the one before; at least four areas of 2 percent or more. Fail: a ground over 80 percent with
   the next area under 15 (today's Paper, Tallit, Bound, Volume, Lapis). From 120 plates, consistent with his own counts.
2. **Give the middle tones real area.** At least 20 percent of the screen between L 0.45 and 0.72 (plates' 10th percentile 19 to
   25; median 46). Today's palettes have 2 to 6. A mid-tone frame, rail, band or step bar around light reading sheets is the
   simplest way.
3. **Never a white or grey page as the ground.** A light ground should be about L 0.78 to 0.86 with chroma 0.03 to 0.05, warm (buff,
   cream, plaster): Bihbahan #C7B094 / #D7CEC3, Lorsch #DAC7BA. White appears as the largest area in 2 of 120 plates. Pure white is
   for small things: a line, a highlight.
4. **Mean chroma of the whole screen 0.04 to 0.08** (plates' median 0.067), measured on a screenshot. Under 0.03 is outside his
   examples. Over 0.11 is the loud tenth.
5. **One strong colour, about a tenth of the screen, chroma about 0.13** (plates: 0.07 to 0.20 on 5 to 19 percent). Not a 1 percent
   link colour: a band, a tab, a filled mark big enough to be counted.
6. **Warm field, cool partner, by default.** In the plates the ground is red, ochre or near-neutral in 106 of 120, and the strong
   colour red or orange in 100; blue is most often the small partner. A deep blue ground is legitimate (Gawhar Shad, Sircali) but
   then the partner is warm and bright and sits inside pale outlines.
7. **Read on a sheet, frame with a ground.** Body text 7:1 is impossible on any ground between about L 0.47 and 0.67. Put long
   reading (transcripts, sources) on a light sheet that is the second area, and let a mid-tone or dark ground carry the frame, the
   menu and large type only. Test: every paragraph of body text sits on a surface of L 0.80 or more (or 0.30 or less).
8. **Threads are fills, not text.** Strong colours as patches, rules and the "now" bar, with words beside them in the text colour;
   when a thread must be words, use the darkened variant in `palettes.json` and accept that it loses hue.
9. **Hairlines lighter or brighter than both sides.** Between two fields, a thin line of a third colour (Ushak's cream and yellow,
   Gawhar Shad's pale outlines, Martinez's white trim) rather than a darker grey rule. Test: the boundary colour's L is outside the
   two fields' L range.
10. **No flat fields.** A ground should vary by about 0.1 to 0.2 in L across the screen and by up to about 10 degrees in hue
    (plates: the largest area spans 0.09 to 0.24 in L, hue spread about 10 degrees), as light falling across it, a weave, a paper.
    Test: the largest area splits into two or more clusters.
11. **Keep the dark and light pattern good in grey.** Nine in ten plates span at least about a third of the lightness scale (p5
    to p95 0.36 or more). Check the screenshot in greyscale first, as he did his thumbnails.
12. **For the two audiences of the first screen** (addendum 5): the donor sees one image, and the plates say what reads as made
    with care: a field of colour with a strong small part and visible boundaries, not a white page with grey text. Ushak field,
    Bihbahan page or Gawhar Shad night as the first screen's frame would sit inside his ranges. The rabbi judging the software
    reads for minutes: give him rule 7, a sheet of Lorsch or Bihbahan paper at 9 to 10:1, inside that frame.

The palettes I would try first, as an opinion: **Bihbahan page** for the reading pages (it is a page with writing, light, warm, a
blue "now", an ochre thread), **Ushak field** or **Gawhar Shad night** for the donor's first screen and the archive's frame, and
**Lorsch plaster** as the quiet editing surface. Of the lab's six, **Wool** has the right hierarchy and **Lapis** the right strong
colour; neither has the middle tones or the chroma of the plates' grounds.

## 7. Files

- `plates/colour_pages.json` (scratch): 582 coloured pages with their coloured share.
- `plates/measured.json` (scratch): 146 records (P, B, L, N groups), each with palette, areas, ratios, lightness, chroma, hue
  families, thin share, variation and ground.
- `plates/palettes.json` (scratch): the seven palettes with roles, OKLCH, contrast ratios and every change.
- `m_out/lab6.json` (scratch): the six lab screenshots measured the same way. Scripts in `m_scripts/` (measure.py, agg.py, fam.py,
  pal.py, shot2.py).
