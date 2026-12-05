from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("intfloat/multilingual-e5-small")

sentences = [
    "query: the hydraulic pump is leaking oil",
    "query: la pompe hydraulique fuit de l'huile",
    "query: I like pizza",
]

vectors = model.encode(sentences)

print("Shape:", vectors.shape)

score_fr = util.cos_sim(vectors[0], vectors[1]).item()
score_pizza = util.cos_sim(vectors[0], vectors[2]).item()

print(f"English vs French : {score_fr:.3f}")
print(f"English vs pizza  : {score_pizza:.3f}")