import sqlite3
from pathlib import Path


def test_feedback_table_accepts_one_rating_per_chat_response():
    db = sqlite3.connect(':memory:')
    db.executescript(Path('database/schema.sql').read_text(encoding='utf-8'))
    chat_id = db.execute(
        "INSERT INTO chat_logs(question, answer) VALUES (?, ?)",
        ('Where is my order?', 'Use the order tracking page.')
    ).lastrowid
    db.execute(
        "INSERT INTO chat_feedback(chat_log_id, helpful) VALUES (?, ?)",
        (chat_id, 1)
    )
    db.commit()

    row = db.execute(
        "SELECT helpful FROM chat_feedback WHERE chat_log_id=?", (chat_id,)
    ).fetchone()
    assert row[0] == 1

    try:
        db.execute(
            "INSERT INTO chat_feedback(chat_log_id, helpful) VALUES (?, ?)",
            (chat_id, 0)
        )
    except sqlite3.IntegrityError:
        pass
    else:
        raise AssertionError('A chat response must accept only one feedback rating.')
