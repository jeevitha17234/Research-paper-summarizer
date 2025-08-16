import numpy as np
import hashlib
from sentence_transformers import SentenceTransformer
from config import CACHE_DIR, EMBED_MODEL_NAME

embedder = SentenceTransformer(EMBED_MODEL_NAME)

def sha1(text: str) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()

def chunk_text_by_words(text, words_per_chunk):
    words = text.split()
    return [" ".join(words[i:i+words_per_chunk]) for i in range(0, len(words), words_per_chunk)]

def embed_chunks(chunks, cache_key=None):
    if cache_key:
        cache_path = CACHE_DIR / f"{cache_key}_embeddings.npy"
        if cache_path.exists():
            return np.load(cache_path)
    emb = embedder.encode(chunks, convert_to_numpy=True, show_progress_bar=True)
    if cache_key:
        np.save(CACHE_DIR / f"{cache_key}_embeddings.npy", emb)
    return emb
