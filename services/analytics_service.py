from database.db import get_db

def get_analytics():
    db = get_db()
    total = db.execute("SELECT COUNT(*) AS n FROM chat_logs").fetchone()["n"]
    fallbacks = db.execute("SELECT COUNT(*) AS n FROM chat_logs WHERE was_fallback=1").fetchone()["n"]
    top = db.execute(
        """SELECT question, COUNT(*) AS count FROM chat_logs
           GROUP BY question ORDER BY count DESC LIMIT 5"""
    ).fetchall()
    daily = db.execute(
        """SELECT DATE(created_at) AS day, COUNT(*) AS count
           FROM chat_logs WHERE created_at >= datetime('now', '-6 days')
           GROUP BY DATE(created_at) ORDER BY day ASC"""
    ).fetchall()
    categories = db.execute(
        """SELECT COALESCE(f.category, 'Unmatched') AS category, COUNT(*) AS count
           FROM chat_logs c LEFT JOIN faqs f ON f.id = c.matched_faq_id
           GROUP BY COALESCE(f.category, 'Unmatched') ORDER BY count DESC LIMIT 8"""
    ).fetchall()
    feedback = db.execute(
        """SELECT COUNT(*) AS total,
                  COALESCE(SUM(CASE WHEN helpful=1 THEN 1 ELSE 0 END),0) AS helpful,
                  COALESCE(SUM(CASE WHEN helpful=0 THEN 1 ELSE 0 END),0) AS not_helpful
           FROM chat_feedback"""
    ).fetchone()
    unanswered = db.execute(
        """SELECT question, COUNT(*) AS count, MAX(created_at) AS last_asked
           FROM chat_logs WHERE was_fallback=1
           GROUP BY LOWER(TRIM(question)) ORDER BY count DESC, last_asked DESC LIMIT 10"""
    ).fetchall()
    return {
        "total_questions": total,
        "fallback_count": fallbacks,
        "match_rate": round(((total - fallbacks) / total) * 100, 1) if total else 0,
        "top_questions": [dict(x) for x in top],
        "daily": [dict(x) for x in daily],
        "categories": [dict(x) for x in categories],
        "feedback": dict(feedback),
        "unanswered_questions": [dict(x) for x in unanswered]
    }
