import json
import sys
from pathlib import Path

from chunking import build_chunks

sys.stdout.reconfigure(encoding="utf-8")

all_chunks = []
for path in sorted(Path("data/parsed").glob("faa-*.json")):
    with open(path, encoding="utf-8") as file:
        pages = json.load(file)
    chunks = build_chunks(pages)
    all_chunks.extend(chunks)
    print(path.name, "|", len(chunks), "chunks")

with open("data/parsed/chunks.json", "w", encoding="utf-8") as file:
    json.dump(all_chunks, file, ensure_ascii=False)

tables = sum(1 for chunk in all_chunks if chunk["type"] == "table")
lengths = [len(chunk["text"]) for chunk in all_chunks]
print("Total chunks:", len(all_chunks), "| table chunks:", tables)
print("Shortest:", min(lengths), "| longest:", max(lengths), "| average:", round(sum(lengths) / len(lengths)))