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

Not tested yet: Airframe 523, 954 and Powerplant 452, 457.

## Decisions
- Keep the plain text of every page, and add tables when the finder finds them.
- Cite the PDF page number.
- The two manuals can give different values for the same topic (for example 28V/12V in Airframe, 24 VDC in Powerplant), so the source file name stays with every chunk.

## Known limitations
- Dimension drawings and some merged-cell tables are not read correctly.
- Possible future fix: render the page as an image and read it with a vision model.