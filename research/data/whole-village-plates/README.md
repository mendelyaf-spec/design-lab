# The colour photographs, measured

Mendel, 2026-12-10: "There are full color photos in the books. Absolutely Make sure that you use that to your advantage".

These are the scripts and the numbers behind the counts on `lab/colour.html`. Nothing here is served by the site. No picture from the
books is kept here, only numbers taken from them.

- `plates_def.py`: which photographs were measured (Book 4, chapter 7, and nine from Book 3, chapter 19), with the page of each and
  the amounts Alexander himself gives where he gives them.
- `detect.py`: finds the pictures on each scanned page. `b4-boxes.json`, `b3-boxes.json`: what it found.
- `measure.py`: reads each picture against its own page's paper as white, groups its colours, and writes `plates.json`.
- `analyse.py`: what the 56 Book 4 photographs have in common (dark, strong, quiet, how unequal, kinds of colour, tone of each hue).
  Writes `summary.json`.
- `strips.py`: gathers ten of them into a few named colours each, for the strips on the colour page. Writes `strips.json`.

To run them again a session needs the two scanned books, Python with numpy, scipy, scikit-learn and Pillow, and the pages as pictures:

    pdftoppm -f 177 -l 262 -r 150 -png <Book 4 pdf> b4/p
    pdftoppm -f 629 -l 652 -r 150 -png <Book 3 pdf> b3/p
    python3 detect.py b4 && python3 detect.py b3 && python3 measure.py && python3 analyse.py && python3 strips.py

Limits, said plainly: the scan of Book 4 is strongly compressed (its colour layer is 120 dots per inch). Amounts and light and dark
survive that. Pale tints do not always. A better scan would give better hues.
