
from database.db import get_db
from services.faq_service import get_faq

FALLBACK = (
    "I couldn't find a sufficiently reliable answer in the FAQ knowledge base. "
    "Try one of the related questions below, rephrase your question, or contact support."
)


def classify_confidence(score, threshold):
    """Describe retrieval relevance; this is not a calibrated probability."""
    if score >= 0.65:
        return "high", "Strong semantic match"
    if score >= threshold:
        return "medium", "Possible match — check that it answers your question"
    return "low", "No reliable match found"


def answer_question(question, matcher, threshold, category=None, user_id=None):
    candidates = matcher.match_top(question, category=category, top_k=3)
    best = candidates[0] if candidates else None

    faq_id = best["faq_id"] if best else None
    score = best["similarity"] if best else 0.0

    faq = get_faq(faq_id) if faq_id is not None else None
    fallback = faq is None or score < threshold

    confidence_level, confidence_message = classify_confidence(
        score, threshold
    )

    answer = FALLBACK if fallback else faq["answer"]

    suggestion_source = candidates if fallback else candidates[1:]

    suggestions = [
        {
            "question": item["question"],
            "category": item["category"],
            "similarity": round(item["similarity"], 4)
        }
        for item in suggestion_source
    ]

    db = get_db()

    db.execute(
        """INSERT INTO chat_logs
           (question, answer, matched_faq_id, similarity, was_fallback)
           VALUES (?, ?, ?, ?, ?)""",
        (
            question,
            answer,
            None if fallback else faq_id,
            score,
            int(fallback)
        )
    )

    db.commit()

    chat_log_id = db.execute(
        "SELECT last_insert_rowid() AS id"
    ).fetchone()["id"]

    return {
        "chat_log_id": chat_log_id,
        "answer": answer,
        "confidence": round(score, 4),
        "confidence_level": confidence_level,
        "confidence_message": confidence_message,
        "matched": not fallback,
        "faq_id": None if fallback else faq_id,
        "matched_question": (
            None if faq is None or fallback else faq["question"]
        ),
        "category": None if fallback else faq["category"],
        "suggestions": suggestions,
        "alternatives": suggestions if not fallback else []
    }
