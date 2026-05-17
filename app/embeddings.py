from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "intfloat/multilingual-e5-base"
)

def get_embedding(text):
    embedding = model.encode(text)
    return embedding.tolist()