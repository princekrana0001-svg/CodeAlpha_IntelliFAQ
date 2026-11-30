# IntelliFAQ — Intelligent FAQ Chatbot

An intelligent, AI-powered FAQ chatbot built with **Python, Flask, Sentence Transformers, and semantic search**. IntelliFAQ understands natural-language questions and retrieves the most relevant answers from a structured FAQ knowledge base.

Designed as **CodeAlpha AI Internship — Task 2**.

## Features

- **AI-powered semantic search:** Understands the meaning and context of user questions.
- **Sentence Transformers:** Uses `all-MiniLM-L6-v2` for text embeddings.
- **Cosine similarity:** Finds and ranks the closest matching FAQ questions.
- **Smart fallback:** Provides a fallback response when no reliable answer is found.
- **Related suggestions:** Displays relevant FAQ questions when available.
- **Category filtering:** Explore FAQs by topic.
- **Interactive chatbot:** Clean and responsive chat interface.
- **Dark and light themes:** Dark mode by default with a theme toggle.
- **No login required:** Start chatting immediately without registration.
- **Local conversation history:** Stores the latest 15 question-and-answer conversations in browser Local Storage.
- **Persistent browser history:** Conversations remain available after refreshing the page.
- **Clear history:** Remove saved conversations whenever needed.
- **User feedback:** Helpful and not-helpful feedback for chatbot responses.
- **Automatic FAQ loading:** Imports FAQs from the CSV file when the database is empty.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| Sentence Transformers | Text embeddings |
| all-MiniLM-L6-v2 | Semantic language model |
| scikit-learn | Cosine similarity |
| SQLite | FAQ, chat and feedback storage |
| HTML5 | Frontend structure |
| CSS3 | Styling and responsive design |
| JavaScript | Chat interactions and Local Storage |

## How It Works

1. The user enters a question in the chatbot.
2. The question is converted into a semantic embedding.
3. The FAQ knowledge base is searched using cosine similarity.
4. The system ranks the closest matching FAQ questions.
5. The similarity threshold determines whether a reliable answer is available.
6. The chatbot returns the matching answer or a fallback response.
7. Related FAQ suggestions are displayed when available.

> Similarity scores indicate retrieval relevance and are not calibrated probabilities.

## Project Structure

```text
CodeAlpha_FAQChatbot/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── LICENSE
│
├── database/
│   ├── db.py
│   └── schema.sql
│
├── engine/
│   ├── faq_matcher.py
│   └── nlp_engine.py
│
├── routes/
│   └── chat_routes.py
│
├── services/
│   ├── chat_service.py
│   └── faq_service.py
│
├── data/
│   └── faqs.csv
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       ├── chat.js
│       └── theme.js
│
├── tests/
│
└── utils/
```

## Installation and Setup

### Prerequisites

- Python 3.12 recommended
- Git
- VS Code (recommended)

### 1. Clone the repository

```bash
git clone https://github.com/princekrana0001-svg/CodeAlpha_IntelliFAQ.git
```

### 2. Navigate to the project directory

```bash
cd CodeAlpha_IntelliFAQ
```

### 3. Create a virtual environment

```bash
py -3.12 -m venv .venv
```

### 4. Activate the virtual environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

### 7. Open in your browser

```text
http://127.0.0.1:5000
```

No account or login is required.

**Note:** On the first startup, Sentence Transformers may download the language model. This can take some time depending on your internet connection.

## FAQ Knowledge Base

The chatbot uses:

```text
data/faqs.csv
```

CSV format:

```csv
question,answer,category
How can I reset my password?,Use the Forgot Password option.,Account
How do I track my order?,Open Orders to check your order status.,Orders
```

To add more FAQs, update the CSV file with the appropriate questions, answers, and categories.

When the SQLite database contains no FAQ records, the application automatically loads the FAQ entries from this CSV file.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Application health and FAQ count |
| GET | `/api/categories` | Retrieve available categories |
| POST | `/api/chat` | Submit a question and retrieve an answer |
| GET | `/api/chat/history` | Compatibility endpoint |
| POST | `/api/feedback` | Submit chatbot feedback |

### Example Chat Request

```json
{
  "question": "How can I reset my password?",
  "category": ""
}
```

## Conversation Storage

- The latest 15 question-and-answer conversations are stored in browser Local Storage.
- Older conversations are automatically removed when the limit is exceeded.
- Refreshing the page does not remove saved browser history.
- Users can clear their saved history through the Clear button.
- Chat responses and feedback are also stored in the local SQLite database.

## Configuration

The application uses `config.py` for settings such as:

- Application environment
- Secret key
- Similarity threshold
- Database path

Keep private environment variables and local database files out of the public repository.

## Running Tests

```bash
pytest -v
```

## Future Improvements

- Expand the FAQ knowledge base.
- Add multilingual question support.
- Improve semantic search accuracy.
- Add more advanced conversational context.
- Introduce additional FAQ categories.

## Internship Information

**Program:** CodeAlpha AI Internship  
**Project:** Task 2 — FAQ Chatbot  
**Project Name:** IntelliFAQ

## Author

**Prince Rana**

- GitHub: https://github.com/princekrana0001-svg

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
