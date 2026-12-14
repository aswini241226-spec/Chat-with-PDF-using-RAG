import faiss
import numpy as np

class VectorStore:
    def __init__(self):
        self.index, self.chunks = None, []
    def build(self, chunks, vectors):
        vectors = np.asarray(vectors, dtype="float32")
        if not chunks or vectors.ndim != 2: raise ValueError("No valid chunks or embeddings.")
        self.index = faiss.IndexFlatIP(vectors.shape[1])
        self.index.add(vectors)
        self.chunks = chunks
    def search(self, query_vector, top_k=4):
        if self.index is None: return []
        scores, ids = self.index.search(np.asarray(query_vector, dtype="float32"),
                                        min(top_k, len(self.chunks)))
        return [{**self.chunks[int(i)], "score": float(s)}
                for s, i in zip(scores[0], ids[0]) if i >= 0]
