import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

HARD = {
    "faa-amt-airframe-8083-31B.json": [513, 386, 447, 523, 954],
    "faa-amt-powerplant-8083-32B.json": [230, 210, 453, 452, 457],
}

for path in sorted(Path("data/parsed").glob("*.json")):
    with open(path, encoding="utf-8") as file:
        pages = json.load(file)

    tables = sum(len(p["tables"]) for p in pages)
    empty = sum(1 for p in pages if p["text"].strip() == "")
    print(path.name)
    print("  pages:", len(pages), "| tables:", tables, "| empty pages:", empty)
    print("  fields:", list(pages[0].keys()))

    for number in HARD[path.name]:
        record = pages[number - 1]
        print("  page", number, "|", len(record["text"]), "chars |", len(record["tables"]), "tables |", record["section"])