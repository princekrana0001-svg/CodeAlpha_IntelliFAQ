import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

class FAQMatcher:
    def __init__(self, embedding_engine):
        self.embedding_engine = embedding_engine
        self._faq_ids = []
        self._questions = []
        self._categories = []
        self._embeddings = None

    def rebuild(self, faqs):
        self._faq_ids = [row["id"] for row in faqs]
        self._questions = [row["question"] for row in faqs]
        self._categories = [row["category"] or "General" for row in faqs]
        self._embeddings = (
            self.embedding_engine.encode(self._questions)
            if self._questions else None
        )

    def match_top(self, question, category=None, top_k=3):
        if self._embeddings is None or not self._faq_ids:
            return []
        indices = [
            i for i, value in enumerate(self._categories)
            if category is None or value.casefold() == category.casefold()
        ]
        if not indices:
            return []
        query_embedding = self.embedding_engine.encode([question])
        candidate_embeddings = self._embeddings[indices]
        scores = cosine_similarity(query_embedding, candidate_embeddings)[0]
        ranked = np.argsort(scores)[::-1][:max(1, int(top_k))]
        results = []
        for rank_index in ranked:
            original_index = indices[int(rank_index)]
            results.append({
                "faq_id": self._faq_ids[original_index],
                "question": self._questions[original_index],
                "category": self._categories[original_index],
                "similarity": float(scores[int(rank_index)])
            })
        return results

    def match(self, question, category=None):
        results = self.match_top(question, category=category, top_k=1)
        if not results:
            return None, 0.0
        return results[0]["faq_id"], results[0]["similarity"]
