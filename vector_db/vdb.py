import numpy as np

class VectorDB:
    def __init__(self):
        self.vectors = {}  # user_id -> vector

    def add_user(self, user_id, vector):
        self.vectors[user_id] = vector

    def search(self, query_vec, top=10):
        results = []
        for uid, vec in self.vectors.items():
            score = np.dot(query_vec, vec) / (np.linalg.norm(query_vec) * np.linalg.norm(vec))
            results.append({"user_id": uid, "score": score})
        results.sort(key=lambda x: x["score"], reverse=True)
        return results[:top]
