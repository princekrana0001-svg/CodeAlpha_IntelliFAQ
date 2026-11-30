
const HISTORY_KEY = 'intellifaq-anonymous-history';
const MAX_HISTORY = 15;

function readHistory() {
    try {
        const rows = JSON.parse(localStorage.getItem(HISTORY_KEY) || '[]');
        return Array.isArray(rows) ? rows.slice(-MAX_HISTORY) : [];
    } catch (error) {
        return [];
    }
}

// Save latest 15 question-answer conversations
function saveTurn(turn) {
    try {
        const rows = readHistory();

        rows.push({
            question: turn.question,
            answer: turn.answer,
            meta: turn.meta || '',
            chat_log_id: turn.chat_log_id || null,
            timestamp: new Date().toISOString()
        });

        localStorage.setItem(
            HISTORY_KEY,
            JSON.stringify(rows.slice(-MAX_HISTORY))
        );

        updateHistoryStatus();
    } catch (error) {
        historyStatus.textContent = 'Could not save history';
    }
}

const form = document.getElementById('chat-form');
const input = document.getElementById('question');
const messages = document.getElementById('messages');
const send = document.getElementById('send');
const categorySelect = document.getElementById('category-select');
const historyStatus = document.getElementById('history-status');

function updateHistoryStatus() {
    const count = readHistory().length;
    historyStatus.textContent = `${count}/15 conversations saved`;
}

function addMessage(text, who, meta = '', chatLogId = null) {
    const row = document.createElement('div');
    row.className = `message ${who}`;

    const avatar = document.createElement('div');
    avatar.className = 'avatar';
    avatar.textContent = who === 'bot' ? '✦' : 'You';

    const bubble = document.createElement('div');
    bubble.className = 'bubble';
    bubble.textContent = text;

    if (meta) {
        const m = document.createElement('div');
        m.className = 'meta';
        m.textContent = meta;
        bubble.appendChild(m);
    }

    if (who === 'bot' && chatLogId) {
        const actions = document.createElement('div');
        actions.className = 'feedback-actions';

        const label = document.createElement('span');
        label.textContent = 'Was this helpful?';

        const yes = document.createElement('button');
        yes.type = 'button';
        yes.textContent = '👍 Yes';

        const no = document.createElement('button');
        no.type = 'button';
        no.textContent = '👎 No';

        const status = document.createElement('small');
        status.className = 'feedback-status';

        async function sendFeedback(helpful) {
            yes.disabled = true;
            no.disabled = true;

            try {
                const r = await fetch('/api/feedback', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        chat_log_id: chatLogId,
                        helpful
                    })
                });

                const d = await r.json();

                if (!r.ok) {
                    throw new Error(d.error || 'Could not submit feedback');
                }

                status.textContent = 'Thanks for your feedback!';
            } catch (e) {
                status.textContent = e.message;
                yes.disabled = false;
                no.disabled = false;
            }
        }

        yes.addEventListener('click', () => sendFeedback(true));
        no.addEventListener('click', () => sendFeedback(false));

        actions.append(label, yes, no, status);
        bubble.appendChild(actions);
    }

    row.append(avatar, bubble);
    messages.appendChild(row);
    messages.scrollTop = messages.scrollHeight;

    return row;
}

function showTyping() {
    const row = addMessage('IntelliFAQ is thinking…', 'bot');
    row.classList.add('typing-row');

    row.querySelector('.bubble').innerHTML =
        '<span class="typing-dots"><i></i><i></i><i></i></span>';

    return row;
}

function addSuggestions(items) {
    if (!items || !items.length) return;

    const wrap = document.createElement('div');
    wrap.className = 'alternatives';

    const label = document.createElement('div');
    label.className = 'alternatives-label';
    label.textContent = 'Related FAQ questions — tap one to ask it';

    wrap.append(label);

    items.forEach(item => {
        const b = document.createElement('button');
        b.type = 'button';
        b.className = 'alternative-btn';

        b.textContent =
            `${item.question} · relevance ${(item.similarity * 100).toFixed(1)}%`;

        b.addEventListener('click', () => {
            input.value = item.question;
            ask(item.question);
        });

        wrap.append(b);
    });

    messages.append(wrap);
    messages.scrollTop = messages.scrollHeight;
}

// Ask chatbot
async function ask(q) {
    q = q.trim();

    if (!q) return;

    addMessage(q, 'user');

    input.value = '';
    send.disabled = true;
    send.textContent = '...';

    const typing = showTyping();

    try {
        const res = await fetch('/api/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                question: q,
                category: categorySelect.value
            })
        });

        const data = await res.json();

        if (!res.ok) {
            throw new Error(data.error || 'Request failed');
        }

        typing.remove();

        const label = (data.confidence_level || 'unknown').toUpperCase();

        const meta = data.matched
            ? `${label} RELEVANCE · ${data.confidence_message || ''} · ${(data.confidence * 100).toFixed(1)}% · ${data.category}`
            : `${label} RELEVANCE · ${data.confidence_message || 'No reliable match'} · best score ${(data.confidence * 100).toFixed(1)}%`;

        addMessage(data.answer, 'bot', meta, data.chat_log_id);

        addSuggestions(data.suggestions || data.alternatives);

        // Save question and answer together
        saveTurn({
            question: q,
            answer: data.answer,
            meta,
            chat_log_id: data.chat_log_id || null
        });

    } catch (e) {
        typing.remove();
        addMessage(e.message, 'bot');
    } finally {
        send.disabled = false;
        send.textContent = 'Send ↑';
        input.focus();
    }
}

// Load FAQ categories
async function loadCategories() {
    try {
        const r = await fetch('/api/categories');
        const cats = await r.json();

        cats.forEach(c => {
            const o = document.createElement('option');
            o.value = c;
            o.textContent = c;
            categorySelect.append(o);
        });
    } catch (e) {
        historyStatus.textContent = 'Categories unavailable';
    }
}

// Restore history from browser Local Storage
function loadHistory() {
    const rows = readHistory();

    messages.replaceChildren();

    if (!rows.length) {
        addMessage(
            'No saved conversations yet. Ask your first question!',
            'bot'
        );

        historyStatus.textContent = 'No history yet';
        return;
    }

    rows.forEach(item => {
        addMessage(item.question, 'user');

        addMessage(
            item.answer,
            'bot',
            item.meta || 'Saved response',
            item.chat_log_id
        );
    });

    historyStatus.textContent =
        `Loaded ${rows.length} of 15 saved conversations`;

    messages.scrollTop = messages.scrollHeight;
}

// Clear saved history
function clearChat() {
    const confirmed = confirm(
        'Are you sure you want to clear your saved chat history?'
    );

    if (!confirmed) return;

    localStorage.removeItem(HISTORY_KEY);

    messages.replaceChildren();

    addMessage(
        'Chat history cleared! Ask me a new question.',
        'bot'
    );

    updateHistoryStatus();
}

// Event listeners
form.addEventListener('submit', e => {
    e.preventDefault();
    ask(input.value);
});

document.querySelectorAll('[data-question]').forEach(b => {
    b.addEventListener('click', () => ask(b.dataset.question));
});

document.getElementById('history-btn').addEventListener('click', loadHistory);

document.getElementById('clear-chat-btn').addEventListener('click', clearChat);

// Initialize
loadCategories();
updateHistoryStatus();
