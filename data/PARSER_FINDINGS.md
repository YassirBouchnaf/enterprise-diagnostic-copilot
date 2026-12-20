# Parser findings on hard pages

Tools tested: PyMuPDF text extraction and PyMuPDF table finder.
Page numbers are PDF (viewer) pages.

| Page | Manual | Type | Result |
|---|---|---|---|
| 513 | Airframe | Table | Plain text is scrambled (column by column). Table finder gives correct rows, with small noise (extra column, stray cell, junk last row). |
| 386 | Airframe | Drawing with dimension labels and small data block | No table found (lines and text strategies). Plain text separates labels from numbers. Not usable for dimension questions. Known limitation. |
| 230 | Powerplant | Tables | 2 tables found. |
| 210 | Powerplant | Tables | 3 tables found, one messy (merged cells repeated across columns). |
| 447 | Airframe | Diagram | No table found (correct). |
| 453 | Powerplant | Diagram | No table found (correct). |
| 680 | Airframe | Normal text (control page) | No table found (correct). |



## Decisions
- Keep the plain text of every page, and add tables when the finder finds them.
- Cite the PDF page number.
- The two manuals can give different values for the same topic (for example 28V/12V in Airframe, 24 VDC in Powerplant), so the source file name stays with every chunk.

## Known limitations
- Dimension drawings and some merged-cell tables are not read correctly.
- Possible future fix: render the page as an image and read it with a vision model.

## Footer removal
- The footer is the printed page number at the bottom of a page (`9-97`, `xix`).
- The text order inside the PDF is not reliable. The footer was the last line on most pages, but the first or a middle line on 15 of 17 tested pages. So the parser uses the position on the page.
- Rule: a word is a footer if it has the footer shape and sits below 92% of the page height. Real footers were measured at 0.94, real content reaches about 0.90.
- Airframe: 1050 pages with exactly 1 footer word, 2 with none (cover and title page), 0 with two or more.
- Powerplant: 498 pages with exactly 1 footer word, 2 with none (not inspected yet), 0 with two or more.
- Pages 20 and 23 (Airframe) are tables of contents with many footer-like entries. The position rule keeps them.
- Page 395 (Airframe) contains only a page number, so its text is empty after cleaning.

## Hyphens
- 233 lines end with a hyphen in the Airframe manual.
- 35 were checked (15 first, 20 random): all are real compound hyphens (fixed-wing, high-performance). No rule is applied, because joining them would destroy words.
- Not checked: the Powerplant manual.

## Other known limitation
- Words cut by a stray space, for example "configu ration" (Airframe, page 38). Not measured.

## Tables
- Tool: PyMuPDF table finder, default strategy.
- It is slow. Parsing with tables took 519 seconds for the Airframe manual (1052 pages) and 266 seconds for the Powerplant (500 pages). Text alone takes about 25 seconds for the Airframe. So we parse once and save the result to `data/parsed/`.
- Found: 91 tables in the Airframe, 30 in the Powerplant. These are counts of what the finder found, not of all the tables in the manuals.
- Page 513: the plain text is scrambled, and the finder gives 1 clean table. Page 386 is missed.
- Hard pages with no table found, which matches their type: Airframe 447, 523, 954 and Powerplant 453, 452, 457. Symbol pages 954 (Airframe) and 457 (Powerplant) are read correctly: degree signs and numbers stay together.

## Sections and chapters
- Both PDFs have a table of contents (1594 entries in the Airframe).
- Section = the latest entry that starts at or before the page. Chapter = "Chapter N" plus the title of the next entry, plus Glossary and Index.
- Airframe has 20 chapter labels (17 chapters, Glossary, Index, empty front pages). Powerplant has 14 (11 chapters, Glossary, Index, empty front pages).
- A section can be vague when several entries start on the same page (page 520 gives "Introduction"), which is why the chapter is stored too.
- Empty pages: Airframe 2 (the cover and page 395, which holds only a page number), Powerplant 1 (not inspected).

## Saved output
- `data/parsed/*.json`: 3.9 MB (Airframe) and 2.0 MB (Powerplant). Ignored by Git. Recreate with `src/ingestion/run_ingestion.py` (about 13 minutes).

## Known limitations (current)
- Airframe page 386: dimension drawing. Labels and numbers are separated, and the table finder finds nothing.
- Powerplant page 210: a large table with merged cells gives repeated headers and columns named Col2, Col3.
- Airframe page 38: a word cut by a stray space ("configu ration"), which a keyword search would miss.
- The minus sign can be a long dash (for example "–15 °F" on Airframe page 954). An exact search for "-15" would not match it.