# IntelliFAQ v1.0 Release Checklist

- [ ] Install dependencies in Python 3.12 environment.
- [ ] Start app and open `/api/health`.
- [ ] Register a fresh test user and sign in/out.
- [ ] Confirm one user's chat history is not visible to another user.
- [ ] Test exact FAQ, paraphrase, category filter and unrelated-question fallback.
- [ ] Test helpful and not-helpful feedback.
- [ ] Admin: create, edit, delete FAQ and import a valid CSV.
- [ ] Admin: view users and delete a disposable test account.
- [ ] Analytics: check counts and export CSV.
- [ ] Run `pytest -v`.
- [ ] Before deployment: set production environment variables, HTTPS, persistent database storage and backups.
- [ ] Never upload `.env`, `instance/`, `.venv/`, or user data to GitHub.
