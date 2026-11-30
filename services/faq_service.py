from database.db import get_db

def list_faqs():
    return get_db().execute("SELECT * FROM faqs ORDER BY id DESC").fetchall()

def get_faq(faq_id):
    return get_db().execute("SELECT * FROM faqs WHERE id = ?", (faq_id,)).fetchone()

def create_faq(question, answer, category="General"):
    db = get_db()
    cur = db.execute(
        "INSERT INTO faqs(question, answer, category) VALUES (?, ?, ?)",
        (question.strip(), answer.strip(), category.strip() or "General")
    )
    db.commit()
    return cur.lastrowid

def update_faq(faq_id, question, answer, category="General"):
    db = get_db()
    db.execute(
        "UPDATE faqs SET question=?, answer=?, category=? WHERE id=?",
        (question.strip(), answer.strip(), category.strip() or "General", faq_id)
    )
    db.commit()

def delete_faq(faq_id):
    db = get_db()
    db.execute("DELETE FROM faqs WHERE id=?", (faq_id,))
    db.commit()
