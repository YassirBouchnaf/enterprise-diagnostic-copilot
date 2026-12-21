import json
import sys
import time

import numpy as np
from sentence_transformers import SentenceTransformer

sys.stdout.reconfigure(encoding="utf-8")

with open("data/parsed/chunks.json", encoding="utf-8") as file:
    chunks = json.load(file)

model = SentenceTransformer("intfloat/multilingual-e5-small")
texts = ["passage: " + chunk["text"] for chunk in chunks]

start = time.perf_counter()
vectors = model.encode(texts, batch_size=16, normalize_embeddings=True, show_progress_bar=True)
minutes = (time.perf_counter() - start) / 60

np.save("data/parsed/embeddings.npy", vectors)
print("Shape:", vectors.shape)
print("Time:", round(minutes, 1), "minutes")