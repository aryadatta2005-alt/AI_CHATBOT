# Build Tasks — Music Assistant

## Execution Order

---

**Task 1 — Scaffold the project folder**
Create the directory structure: `music-assistant/` containing `main.py`, `requirements.txt`, `.env`, `.gitignore`, and `static/code.html` (copy the provided HTML file here). Add `GEMINI_API_KEY=` as a placeholder line in `.env` and ensure `.gitignore` excludes `.env`.

---

**Task 2 — Install dependencies**
Populate `requirements.txt` with `fastapi`, `uvicorn[standard]`, `google-generativeai`, `python-dotenv`, and `python-multipart`. Run `pip install -r requirements.txt` to confirm all packages resolve without errors.

---

**Task 3 — Load API key and initialise Gemini**
In `main.py`, use `python-dotenv` to load `GEMINI_API_KEY` from `.env`, configure `google.generativeai` with that key, and instantiate a `GenerativeModel("gemini-2.5-flash-lite")` with the music-domain system instruction. The system instruction must make the bot helpful and non-paranoid — it should answer general music questions and refuse only off-topic, harmful, or piracy-related requests.

---

**Task 4 — Build the `/chat` POST endpoint**
Create a FastAPI `POST /chat` route that accepts `{message: str, history: list}`. Reject blank or whitespace-only messages immediately with HTTP 400. Start a Gemini chat session with the provided history, call `send_message(message)`, and return `{"reply": response.text}`.

---

**Task 5 — Add error handling to `/chat` (429 vs 403 vs generic)**
Wrap the Gemini call in a try/except. For HTTP 429, retry exactly once after `asyncio.sleep(2)`; if it fails again, return the friendly "I'm a little busy right now — please try again in a moment." message. For HTTP 403, `PermissionDenied`, or any `GoogleAPIError`, return the **actual error message** in `{"reply": f"API error: {str(e)}"}` — do NOT merge this into the generic busy message. For all other exceptions, log and return `{"reply": "Something went wrong. Please retry."}`.

---

**Task 6 — Build the `/vision` POST endpoint**
Create a FastAPI `POST /vision` route that accepts `multipart/form-data` with fields `file` (image bytes), `message` (optional string), and `history` (JSON-encoded list). Read the image, build a multimodal Gemini request using `generate_content([image_part, text_part])`, and return `{"reply": response.text}`. Apply the identical 429/403/generic error-handling from Task 5.

---

**Task 7 — Serve the frontend**
Mount the `static/` directory in FastAPI and add a `GET /` route that returns `static/code.html` as an `HTMLResponse`. Confirm the app starts with `uvicorn main:app --reload --port 8000` and the UI loads at `http://localhost:8000`.

---

**Task 8 — Remove all demo/placeholder data from `code.html`**
Inspect `code.html` for any hardcoded sample messages, fake bot replies, dummy conversation history, or placeholder chat bubbles and delete them entirely. The suggestion chips and empty-state illustration are real UI and must be kept; only fabricated conversation content is removed.

---

**Task 9 — Add `marked.js` and wire up Markdown rendering**
Add `<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>` to `code.html`. Wherever a bot reply bubble is inserted into the DOM, set its `innerHTML` to `marked.parse(replyText)` instead of `textContent`. Verify that a response containing `**bold**` and `*italic*` renders as formatted HTML, not raw symbols.

---

**Task 10 — Implement the empty-send guard**
Add an `input` event listener to the text field in `code.html` that sets `sendBtn.disabled = inputEl.value.trim() === ''`. On page load, ensure the button starts disabled. Apply Tailwind classes `opacity-40 cursor-not-allowed` when disabled and restore full opacity when enabled. This guard must also re-disable the button while a response is in-flight.

---

**Task 11 — Wire the text chat input to `/chat`**
On send (button click or Enter key), append a user bubble with the raw input text, show a "typing…" placeholder bot bubble, POST `{message, history}` to `/chat`, then replace the placeholder with the `marked.parse()`-rendered reply. After a successful response, push both turns into `conversationHistory` and scroll the chat to the bottom.

---

**Task 12 — Wire the image upload button to `/vision`**
Add a hidden `<input type="file" accept="image/*">` triggered by the existing upload icon button (add this button to the input bar if not present in the HTML). On file selection, display the filename as a small preview. On send, POST a `FormData` object containing the image file, the current text message, and the JSON-serialised history to `/vision`. Render the response identically to text chat replies.

---

**Task 13 — Wire suggestion chips to auto-send**
Add click listeners to the three suggestion chip buttons so that clicking a chip sets the input field value to the chip's text, hides the empty state, and immediately triggers the send flow — without requiring the user to press Send manually.

---

**Task 14 — End-to-end smoke test and cleanup**
Start the server and verify all of the following: (a) empty input keeps Send disabled, (b) a text message returns a Markdown-rendered reply, (c) an image upload returns a vision-verified reply, (d) a chip click sends correctly, (e) a deliberate bad API key shows the real error message rather than the busy message, (f) no `**` or `*` symbols appear raw in any bot reply.
