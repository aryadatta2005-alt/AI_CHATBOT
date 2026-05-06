# Implementation Plan — Music Assistant

## Stack

| Layer | Technology |
|---|---|
| Frontend | Vanilla JS + Tailwind CSS — **use `code.html` as-is, do not redesign** |
| Backend | FastAPI (Python 3.11+) |
| AI Model | `gemini-2.5-flash-lite` via `google-generativeai` Python SDK |
| Markdown Rendering | `marked.js` via CDN (injected into `code.html`) |
| Config | `python-dotenv` — `GEMINI_API_KEY` loaded from `.env` |
| Server | Uvicorn (dev) |

---

## Project Structure

```
music-assistant/
├── .env                  # GEMINI_API_KEY=your_key_here
├── main.py               # FastAPI app — all routes
├── requirements.txt
└── static/
    └── code.html         # UI — served at /
```

---

## Components — Build Order

### Step 1 — Project Scaffold
Create the folder structure above. Add `requirements.txt`:
```
fastapi
uvicorn[standard]
google-generativeai
python-dotenv
python-multipart
```
Add `.env` with a placeholder key. Add `.gitignore` that excludes `.env`.

---

### Step 2 — FastAPI Entry Point (`main.py`)

**Initialisation**
- Load `GEMINI_API_KEY` from `.env` using `python-dotenv`
- Configure `google.generativeai` with the key
- Instantiate a `GenerativeModel("gemini-2.5-flash-lite")` with the music system instruction (see below)
- Mount `static/` directory; serve `code.html` at `GET /`

**System Instruction (non-paranoid)**
```
You are Music Assistant, a knowledgeable and friendly AI specialised in music.
You help users with: song recommendations, genre explanations, music theory,
artist and album information, lyrics interpretation, songwriting, instruments,
music production, DAWs, music history, and the music industry.

Answer general music questions helpfully. Add brief disclaimers only when
genuinely warranted (e.g. "for personalised instruction, a teacher can help").
Do NOT refuse routine music questions.

Refuse only: requests clearly outside the music domain, harmful instructions,
or content that facilitates copyright piracy.

When the user sends an image, first confirm it is music-related before answering.
If it is not music-related, politely say so and ask for a music-related image.
```

---

### Step 3 — `/chat` POST Endpoint

**Request model**
```python
class ChatRequest(BaseModel):
    message: str
    history: list[dict] = []   # [{role, parts}]
```

**Logic**
1. Reject empty/whitespace `message` with HTTP 400
2. Start a chat session with the provided history
3. Call `chat.send_message(message)`
4. Return `{"reply": response.text}`

**Error handling**
```
429  → retry once after asyncio.sleep(2)
      if still 429 → return {"reply": "I'm a little busy right now — please try again in a moment."}
403 / PermissionDenied / GoogleAPIError → return {"reply": f"API error: {str(e)}"}
Exception → log; return {"reply": "Something went wrong. Please retry."}
```

---

### Step 4 — `/vision` POST Endpoint

**Request:** `multipart/form-data` — fields: `file` (image), `message` (optional text prompt), `history` (JSON string)

**Logic**
1. Read image bytes; detect MIME type
2. Build a Gemini multimodal message: `[image_part, text_part]`
3. Use the same system-instructed model with `generate_content()`
4. Apply identical error-handling rules as `/chat`
5. Return `{"reply": response.text}`

---

### Step 5 — Frontend Wiring (`code.html` modifications only)

> The HTML structure, CSS classes, and visual design must **not** change. Only JS behaviour is added/modified.

**5a — Add `marked.js` via CDN**
```html
<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
```

**5b — Remove all demo/placeholder content**
- Remove any hardcoded sample messages or fake conversation bubbles
- Empty state + suggestion chips remain (they are real UI, not demo data)

**5c — State variables**
```js
let conversationHistory = [];   // [{role, parts: [{text}]}]
let isWaiting = false;
```

**5d — Empty-send guard**
```js
// On every input event:
sendBtn.disabled = inputEl.value.trim() === '' || isWaiting;
// Style: opacity-40 cursor-not-allowed when disabled
```

**5e — Send flow**
1. Read input value; clear field; disable send button
2. Append user bubble (plain text) to chat; hide empty state
3. Append a "typing…" placeholder bubble
4. POST `{message, history}` to `/chat`
5. Replace placeholder with `marked.parse(reply)` rendered inside a bubble `div`
6. Push `{role:"user", parts:[{text}]}` and `{role:"model", parts:[{text:reply}]}` to `conversationHistory`
7. Re-enable send button; scroll to bottom

**5f — Image upload flow**
1. Hidden `<input type="file" accept="image/*">` triggered by the upload icon button
2. On file select: show filename preview below input bar
3. On send: POST `FormData` to `/vision` with file + current message text + JSON history
4. Render reply identically to text chat

**5g — Suggestion chips**
- On click: set input value to chip text; trigger send immediately

**5h — Auto-scroll**
- After each bubble append: `chatEl.scrollTop = chatEl.scrollHeight`

---

### Step 6 — Rate Limiting Awareness

Free tier limits for `gemini-2.5-flash-lite`:
- **15 RPM** (requests per minute)
- **1,000 RPD** (requests per day)
- **1M token context window**
- Multimodal (vision) supported

The 2-second backoff retry on 429 handles burst collisions gracefully within these limits.

---

### Step 7 — Running the App

```bash
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
# Open http://localhost:8000
```
