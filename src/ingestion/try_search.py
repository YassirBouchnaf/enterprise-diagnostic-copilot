import json
import sys

import numpy as np
from sentence_transformers import SentenceTransformer

sys.stdout.reconfigure(encoding="utf-8")

with open("data/parsed/chunks.json", encoding="utf-8") as file:
    chunks = json.load(file)
vectors = np.load("data/parsed/embeddings.npy")
assert len(chunks) == len(vectors), "chunks.json and embeddings.npy are out of sync"

model = SentenceTransformer("intfloat/multilingual-e5-small")

QUESTIONS = [
    "What is the derating factor for a 12V motor?",
    "La pompe hydraulique perd de la pression, que vérifier ?",
    "How do I check the oil level on a turbine engine?",
]

for question in QUESTIONS:
    query = model.encode("query: " + question, normalize_embeddings=True)
    scores = vectors @ query
    best = np.argsort(scores)[::-1][:5]
    print("===", question)
    for index in best:
        chunk = chunks[index]
        preview = chunk["text"][:70].replace("\n", " ")
        print(round(float(scores[index]), 3), "|", chunk["type"], "| p", chunk["page"], "|", chunk["source"][8:12], "|", chunk["section"], "|", preview)