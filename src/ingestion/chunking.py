from transformers import AutoTokenizer
from langchain_text_splitters import RecursiveCharacterTextSplitter

CHUNK_SIZE = 900
CHUNK_OVERLAP = 150
MAX_TABLE_PIECE = 1200
SKIPPED_CHAPTERS = ("Glossary", "Index")
DROPPED_CHAPTERS = ("", "Index")
MAX_TOKENS = 480
tokenizer = AutoTokenizer.from_pretrained("intfloat/multilingual-e5-small")

def split_table(markdown, max_chars=900):
    """Cut a long markdown table into pieces, repeating the header in each piece."""
    lines = markdown.split("\n")
    header = lines[:2]
    rows = lines[2:]
    pieces = []
    current = []
    for row in rows:
        candidate = "\n".join(header + current + [row])
        if current and len(candidate) > max_chars:
            pieces.append("\n".join(header + current))
            current = []
        current.append(row)
    if current:
        pieces.append("\n".join(header + current))
    if not pieces:
        return [markdown]
    return pieces

def count_tokens(text):
    """How many tokens the embedding model sees for this chunk (with its prefix)."""
    return len(tokenizer.encode("passage: " + text))

def shrink(kind, text):
    """Cut a chunk that is too long for the model into smaller pieces."""
    if kind == "table":
        return split_table(text, 500)
    small_splitter = RecursiveCharacterTextSplitter(chunk_size=450, chunk_overlap=50)
    return small_splitter.split_text(text)

def build_chunks(pages):
    """Turn page records into small chunks with source, page, chapter and section."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP
    )
    chunks = []
    for record in pages:
        if record["chapter"] in DROPPED_CHAPTERS:
            continue
        pieces = []
        for text in splitter.split_text(record["text"]):
            pieces.append(("text", text))

        if record["chapter"] not in SKIPPED_CHAPTERS:
            for table in record["tables"]:
                table_pieces = split_table(table, CHUNK_SIZE)
                if max(len(p) for p in table_pieces) <= MAX_TABLE_PIECE:
                    for piece in table_pieces:
                        pieces.append(("table", piece))

        safe_pieces = []
        for kind, text in pieces:
            if count_tokens(text) <= MAX_TOKENS:
                safe_pieces.append((kind, text))
            else:
                for part in shrink(kind, text):
                    safe_pieces.append((kind, part))

        for number, (kind, text) in enumerate(safe_pieces):
            chunks.append({
                "chunk_id": f"{record['source']}|p{record['page']}|{number}",
                "source": record["source"],
                "page": record["page"],
                "chapter": record["chapter"],
                "section": record["section"],
                "type": kind,
                "text": text,
            })
    return chunks