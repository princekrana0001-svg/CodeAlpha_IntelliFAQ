
from flask import Blueprint, current_app, jsonify, request
from database.db import get_db
from services.chat_service import answer_question

chat_bp = Blueprint("chat", __name__)


# Get available FAQ categories
@chat_bp.get("/api/categories")
def categories():
    rows = get_db().execute(
        "SELECT DISTINCT category FROM faqs ORDER BY category COLLATE NOCASE"
    ).fetchall()

    return jsonify([
        row["category"] for row in rows if row["category"]
    ])


# Anonymous chatbot endpoint
@chat_bp.post("/api/chat")
def chat():
    data = request.get_json(silent=True) or {}

    question = (data.get("question") or "").strip()
    category = (data.get("category") or "").strip()

    if not question:
        return jsonify({"error": "Please enter a question."}), 400

    if len(question) > 500:
        return jsonify({
            "error": "Question must be 500 characters or fewer."
        }), 400

    matcher = current_app.extensions["faq_matcher"]
    threshold = current_app.config["SIMILARITY_THRESHOLD"]

    result = answer_question(
        question,
        matcher,
        threshold,
        category=category or None,
        user_id=None
    )

    return jsonify(result)


# Browser Local Storage handles chat history
@chat_bp.get("/api/chat/history")
def chat_history():
    return jsonify([])


# User feedback endpoint
@chat_bp.post("/api/feedback")
def submit_feedback():
    data = request.get_json(silent=True) or {}

    chat_log_id = data.get("chat_log_id")
    helpful = data.get("helpful")
    comment = (data.get("comment") or "").strip()

    if (
        not isinstance(chat_log_id, int)
        or isinstance(chat_log_id, bool)
        or chat_log_id < 1
    ):
        return jsonify({
            "error": "A valid chat response is required."
        }), 400

    if helpful not in (True, False, 0, 1):
        return jsonify({
            "error": "Please choose helpful or not helpful."
        }), 400

    if len(comment) > 500:
        return jsonify({
            "error": "Feedback comment must be 500 characters or fewer."
        }), 400

    db = get_db()

    exists = db.execute(
        "SELECT id FROM chat_logs WHERE id = ?",
        (chat_log_id,)
    ).fetchone()

    if not exists:
        return jsonify({
            "error": "Chat response not found."
        }), 404

    try:
        db.execute(
            """
            INSERT INTO chat_feedback
            (chat_log_id, helpful, comment)
            VALUES (?, ?, ?)
            """,
            (chat_log_id, int(bool(helpful)), comment)
        )

        db.commit()

    except Exception:
        db.rollback()

        return jsonify({
            "error": "Feedback has already been submitted for this response."
        }), 409

    return jsonify({
        "message": "Thanks for your feedback."
    }), 201
