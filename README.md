# IntelliFAQ — CodeAlpha Task 2

**Intelligent FAQ Chatbot** built with Flask, Sentence Transformers, cosine similarity, SQLite, HTML, CSS and JavaScript.

## Core Task 2 features

- Topic/category-based FAQ knowledge base (`data/faqs.csv`).
- Semantic text representation with `sentence-transformers/all-MiniLM-L6-v2`.
- Cosine-similarity matching to rank the closest FAQ questions.
- Best matching answer with a configurable similarity threshold.
- Safe fallback response when no sufficiently relevant FAQ exists.
- Related FAQ suggestions when available.
- Category filter, suggested prompts and interactive chat interface.
- Light/dark theme toggle (dark by default).
- No user login, signup, email verification or Google authentication required.
- Recent conversation history stored locally in the visitor's browser.
- Helpful / not-helpful feedback.
- Separate password-protected admin area for FAQ management and analytics.

> Similarity scores are retrieval relevance signals, not calibrated probabilities. Review FAQ answers before relying on them for important decisions.

## Technology

- Python 3.12 recommended
- Flask
- Sentence Transformers (`all-MiniLM-L6-v2`)
- scikit-learn cosine similarity
- SQLite
- HTML, CSS and JavaScript
- Chart.js for admin analytics

## Run locally (Windows PowerShell)

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
python app.py
```

Open `http://127.0.0.1:5000`. The chatbot is available immediately without creating an account.

## Admin

Open `http://127.0.0.1:5000/admin` to manage FAQs and view analytics. Admin operations remain password-protected. Configure a strong admin password/hash and a unique `SECRET_KEY` in `.env` before using the admin panel beyond local testing.

## Useful endpoints

- `GET /api/health` — application health and FAQ count
- `GET /api/categories` — available FAQ categories
- `POST /api/chat` — semantic FAQ matching
- `GET /api/chat/history` — compatibility endpoint (browser history is local)
- `POST /api/feedback` — save feedback for a chatbot response

Example chat request:

```json
{
  "question": "How can I reset my password?",
  "category": ""
}
```

## FAQ data

Edit `data/faqs.csv` with `category`, `question`, and `answer` columns. Use the admin panel to manage FAQ entries and import CSV data. The semantic index is rebuilt when the app starts and after FAQ updates.

## Tests

```powershell
pytest -v
```

## Deployment

A Gunicorn start command is included:

```bash
gunicorn "app:create_app()" --workers 1 --threads 4 --timeout 180
```

Set environment variables in the hosting provider; do not upload `.env` or database files to a public repository. Use HTTPS, persistent storage for SQLite, a unique secret key, and a strong admin password hash. The first startup downloads the sentence-transformer model and may take longer.

## Security and privacy

- No end-user account or login is required.
- Recent chat history is saved in browser local storage on that device.
- Chat questions and answers are stored in SQLite for aggregate admin reporting; do not enter sensitive personal data.
- Admin FAQ management and analytics remain protected.
- `.env`, local databases and virtual environments should not be committed.

## Project structure

```text
CodeAlpha_FAQChatbot/
├── app.py
├── config.py
├── database/
├── engine/
├── routes/
├── services/
├── templates/
├── static/
├── data/faqs.csv
└── tests/
```

## License

MIT. See `LICENSE`.
