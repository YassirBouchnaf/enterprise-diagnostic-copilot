import re
from pathlib import Path

import pymupdf

FOOTER_PATTERN = r"([A-Z0-9]+-\d+|[ivxlc]+)"
FOOTER_ZONE = 0.92

def clean_text(text):
    """Remove spaces at the edges of each line and delete empty lines."""
    cleaned_lines = []
    for line in text.split("\n"):
        line = line.strip()
        if line != "":
            cleaned_lines.append(line)
    return "\n".join(cleaned_lines)

def read_page_text(page):
    """Get the text of a page, without the printed page number at the bottom."""
    height = page.rect.height
    footer_tops = []
    for word in page.get_text("words"):
        x0, y0, x1, y1, text = word[:5]
        if y0 / height > FOOTER_ZONE and re.fullmatch(FOOTER_PATTERN, text):
            footer_tops.append(y0)
    if footer_tops:
        keep = pymupdf.Rect(0, 0, page.rect.width, min(footer_tops) - 1)
        return page.get_text(clip=keep)
    return page.get_text()

def parse_pdf(path):
    """Read a PDF and return one record per page."""
    doc = pymupdf.open(path)
    source = Path(path).name
    pages = []
    for index, page in enumerate(doc):
        pages.append({
            "source": source,
            "page": index + 1,  # viewer page number, starts at 1
            "text": clean_text(read_page_text(page)),
        })
    return pages


if __name__ == "__main__":
    import sys

    sys.stdout.reconfigure(encoding="utf-8")

    pages = parse_pdf("data/raw_manuals/faa-amt-airframe-8083-31B.pdf")
    print("Pages:", len(pages))

    record = pages[512]
    print("Record:", record["source"], "| page", record["page"], "|", len(record["text"]), "characters")

    empty = sum(1 for p in pages if p["text"].strip() == "")
    print("Pages with no text:", empty)

    for p in pages:
        if p["text"].strip() == "":
            print("Empty page:", p["page"])

    cleaned = pages[512]["text"]
    print("Page 513 lines after cleaning:", len(cleaned.split("\n")))
    
    print("Last line of page 513:", cleaned.split("\n")[-1])