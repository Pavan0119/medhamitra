from embeddings.embed import embed_text
from vector_db.vdb import VectorDB

class MatchingAgent:
    def __init__(self, db):
        self.db = db
        self.vdb = VectorDB()

    def find_matches(self, user_id, top=5):
        profile = self.db.get_profile(user_id)
        if not profile:
            return []

        teach = " ".join(profile["teach_skills"].keys())
        learn = " ".join(profile["learn_skills"].keys())

        teach_vec = embed_text(teach)
        learn_vec = embed_text(learn)

        # Add user's learn_vector to DB dynamically
        self.vdb.add_user(user_id, learn_vec)

        candidates = self.vdb.search(learn_vec, top=20)

        results = []
        for c in candidates:
            if c["user_id"] != user_id:
                results.append({"user_id": c["user_id"], "score": float(c["score"])})

        return results[:top]
