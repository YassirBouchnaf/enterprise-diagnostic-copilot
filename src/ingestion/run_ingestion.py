import json
import sys
import time
from pathlib import Path

from parser import parse_pdf

sys.stdout.reconfigure(encoding="utf-8")

RAW_FOLDER = Path("data/raw_manuals")
OUT_FOLDER = Path("data/parsed")
OUT_FOLDER.mkdir(parents=True, exist_ok=True)

for pdf_path in sorted(RAW_FOLDER.glob("*.pdf")):
    start = time.perf_counter()
    pages = parse_pdf(str(pdf_path))
    out_path = OUT_FOLDER / (pdf_path.stem + ".json")
    with open(out_path, "w", encoding="utf-8") as file:
        json.dump(pages, file, ensure_ascii=False)
    seconds = round(time.perf_counter() - start)
    print(pdf_path.name, "|", len(pages), "pages |", seconds, "seconds | saved to", out_path)