import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from engine.faq_matcher import FAQMatcher

class FakeEmbeddingEngine:
    def encode(self, texts):
        vectors = {
            "password reset": [1.0, 0.0],
            "order status": [0.0, 1.0],
            "query password": [0.9, 0.1],
        }
        return np.array([vectors.get(t, [0.5, 0.5]) for t in texts])

def test_top_matches_are_ranked_and_category_filtered():
    matcher = FAQMatcher(FakeEmbeddingEngine())
    matcher.rebuild([
        {"id": 1, "question": "password reset", "category": "Account"},
        {"id": 2, "question": "order status", "category": "Orders"},
    ])
    results = matcher.match_top("query password", top_k=2)
    assert results[0]["faq_id"] == 1
    assert len(results) == 2
    account_results = matcher.match_top("query password", category="Account", top_k=3)
    assert len(account_results) == 1
    assert account_results[0]["faq_id"] == 1
