
import sqlite3
import csv
from pathlib import Path
from flask import current_app, g


def get_db():
    if "db" not in g:
        db_path = Path(current_app.config["DATABASE_PATH"])
        db_path.parent.mkdir(parents=True, exist_ok=True)

        g.db = sqlite3.connect(db_path)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")

    return g.db


def close_db(_error=None):
    db = g.pop("db", None)

    if db is not None:
        db.close()


def seed_faqs(db):
    count = db.execute("SELECT COUNT(*) FROM faqs").fetchone()[0]

    if count > 0:
        return

    csv_path = Path(current_app.root_path, "data", "faqs.csv")

    if not csv_path.exists():
        current_app.logger.warning("FAQ CSV file not found: %s", csv_path)
        return

    with csv_path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        required_columns = {"question", "answer", "category"}

        if not required_columns.issubset(set(reader.fieldnames or [])):
            raise RuntimeError("FAQ CSV must contain question, answer and category columns.")

        rows = []

        for row in reader:
            question = (row.get("question") or "").strip()
            answer = (row.get("answer") or "").strip()
            category = (row.get("category") or "General").strip()

            if question and answer:
                rows.append((question, answer, category or "General"))

    if rows:
        db.executemany(
            "INSERT INTO faqs (question, answer, category) VALUES (?, ?, ?)",
            rows
        )
        db.commit()
        current_app.logger.info("Loaded %s FAQs from CSV.", len(rows))


def init_db():
    db = get_db()

    schema = Path(
        current_app.root_path,
        "database",
        "schema.sql"
    ).read_text(encoding="utf-8")

    db.executescript(schema)
    seed_faqs(db)
    db.commit()


def init_app(app):
    app.teardown_appcontext(close_db)

    with app.app_context():
        init_db()
