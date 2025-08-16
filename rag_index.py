import faiss

class RAGIndex:
    def __init__(self, dim):
        self.index = faiss.IndexFlatL2(dim)
        self.metadata = []
        self.chunk_texts = []

    def add(self, chunk_embeddings, metadatas, chunk_texts):
        self.index.add(chunk_embeddings)
        self.metadata.extend(metadatas)
        self.chunk_texts.extend(chunk_texts)

    def search(self, query_embedding, top_k=5):
        distances, indices = self.index.search(query_embedding.reshape(1, -1), top_k)
        results = []
        for dist, idx in zip(distances[0], indices[0]):
            if 0 <= idx < len(self.metadata):
                results.append({
                    "distance": float(dist),
                    "metadata": self.metadata[idx],
                    "text": self.chunk_texts[idx]
                })
        return results
