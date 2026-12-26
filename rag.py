import json

import faiss
from sentence_transformers import SentenceTransformer

import config


def load_resources():
    model = SentenceTransformer(config.EMBED_MODEL)
    index = faiss.read_index(str(config.STORE / "index.faiss"))
    text = (config.STORE / "chunks.json").read_text(encoding="utf-8")
    return model, index, json.loads(text)


def search(question, model, index, chunks):
    q = model.encode([question], normalize_embeddings=True)
    _, positions = index.search(q, config.TOP_K)
    return [chunks[i] for i in positions[0] if i >= 0]
