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

def read_tables(page):
    """Find the tables on a page and return each one as markdown text."""
    tables = []
    for table in page.find_tables().tables:
        tables.append(table.to_markdown())
    return tables

def build_sections(doc):
    """For each page, find the title of the latest table-of-contents entry."""
    sections = [""] * len(doc)
    for level, title, start in doc.get_toc():
        if start < 1:
            continue
        for index in range(start - 1, len(doc)):
            sections[index] = title.strip()
    return sections

def build_chapters(doc):
    """For each page, find its chapter, like 'Chapter 12: Hydraulic & Pneumatic Power Systems'."""
    toc = doc.get_toc()
    chapters = [""] * len(doc)
    for number, (level, title, start) in enumerate(toc):
        title = title.strip()
        if start < 1:
            continue
        if title.startswith("Chapter "):
            name = title + ": " + toc[number + 1][1].strip()
        elif title in ("Glossary", "Index"):
            name = title
        else:
            continue
        for index in range(start - 1, len(doc)):
            chapters[index] = name
    return chapters

def parse_pdf(path, with_tables=True):
    """Read a PDF and return one record per page."""
    doc = pymupdf.open(path)
    source = Path(path).name
    pages = []
    sections = build_sections(doc)
    chapters = build_chapters(doc)
    for index, page in enumerate(doc):
        pages.append({
            "source": source,
            "section": sections[index],
            "chapter": chapters[index],
            "page": index + 1,  # viewer page number, starts at 1
            "text": clean_text(read_page_text(page)),
            "tables": read_tables(page) if with_tables else [],

        })
    return pages


if __name__ == "__main__":
    import sys
    import time

    sys.stdout.reconfigure(encoding="utf-8")

    start = time.perf_counter()
    pages = parse_pdf("data/raw_manuals/faa-amt-airframe-8083-31B.pdf", with_tables=False)
    seconds = round(time.perf_counter() - start)
    print("Pages:", len(pages), "| time:", seconds, "seconds")

    record = pages[512]
    print("Record:", record["source"], "| page", record["page"], "|", len(record["text"]), "characters")
    print("Tables on page 513:", len(record["tables"]))
    print("Tables in the whole manual:", sum(len(p["tables"]) for p in pages))

    empty = sum(1 for p in pages if p["text"].strip() == "")
    print("Pages with no text:", empty)

    print("Section of page 513:", record["section"])
    print("Section of page 700:", pages[699]["section"])
    print("Section of page 10:", repr(pages[9]["section"]))
    
    print("Chapter of page 520:", pages[519]["chapter"])
    print("Chapter of page 700:", pages[699]["chapter"])
    print("Chapter of page 1000:", pages[999]["chapter"])
    print("Chapter of page 1040:", pages[1039]["chapter"])
    print("Different chapter labels:", len(set(p["chapter"] for p in pages)))
