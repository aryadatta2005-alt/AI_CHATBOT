# Product Requirements Document — Music Assistant

## Vision

Music Assistant is a mobile-first AI chatbot that gives anyone — casual listeners, aspiring musicians, and producers alike — an intelligent, conversational companion for everything music. Powered by Gemini, it delivers genre explanations, song recommendations, music theory guidance, lyric help, and production advice through a clean, distraction-free chat interface.

---

## Target User

| Segment | Description |
|---|---|
| Casual Listener | Wants song recommendations, mood playlists, and artist info without music jargon |
| Aspiring Musician | Learning guitar, piano, or theory; needs approachable explanations |
| Home Producer | Wants DAW comparisons, mixing basics, and sound design guidance |
| Music Student | Researching genres, history, and industry structure |

Primary device: **mobile** (iOS/Android browser or PWA). Desktop supported as a secondary target.

---

## Must-Have Features

### 1. Topic-Specialised Chat
- Chat interface backed by `gemini-2.5-flash-lite` with a music-domain system instruction
- Bot answers questions about: genres, artists, discographies, instruments, music theory, lyrics, song meaning, production, recommendations, and music history
- Bot adds disclaimers where relevant (e.g. "consult a qualified teacher for personalised instruction") but does **not** refuse routine domain questions
- Off-topic requests (coding help, medical advice, financial advice) receive a polite redirect, not a hard error

### 2. Suggestion Chips / Empty State
- Three tappable starter prompts displayed before the first message: "Recommend songs for studying", "Explain lo-fi hip-hop", "Help me write a chorus"
- Tapping a chip pre-fills the input and sends immediately
- Empty state disappears as soon as the first message is exchanged

### 3. Image Upload with Topic Verification
- Image upload button in the input bar
- Uploaded images are sent to a `/vision` POST endpoint
- Gemini inspects the image and confirms it is music-related before answering (sheet music, album covers, instruments, DAW screenshots, etc.)
- Non-music images receive a polite redirect: "This image doesn't seem music-related. Try uploading an instrument, album cover, or sheet music."

### 4. Empty-Send Guard
- The Send button is **disabled and visually muted** when the input field is empty or contains only whitespace
- Guard enforced in frontend JS; backend also rejects blank payloads with HTTP 400

### 5. Markdown Rendering
- All bot responses are rendered as HTML via `marked.js` (CDN)
- Bold (`**text**`), italics (`*text*`), bullet lists, and numbered lists display as formatted text, never as raw symbols

### 6. Error Handling — User-Visible
| Error | User-Facing Message |
|---|---|
| HTTP 429 (rate limit) — retry failed | "I'm a little busy right now — please try again in a moment." |
| HTTP 403 / PermissionDenied / GoogleAPIError | Actual error message shown verbatim, e.g. "API key invalid or has no permissions for this project." |
| All other exceptions | "Something went wrong. Please retry." |

### 7. Conversation History
- Full conversation history is maintained client-side and sent with every request so Gemini has multi-turn context
- History is session-scoped (resets on page reload)

---

## Non-Goals

- User authentication or persistent accounts
- Music playback or Spotify/Apple Music integration
- Real-time lyrics retrieval (copyright-safe summaries only)
- Push notifications
- Dark mode toggle (light mode only for v1)
- Any advice on prescription medication, legal strategy, or financial investment

---

## Success Criteria

| Metric | Target |
|---|---|
| Empty-send blocked | 100% of attempts — no blank API calls |
| Markdown renders correctly | ** and * never appear as raw text in the UI |
| Off-topic redirect accuracy | Bot redirects non-music questions without refusing music questions |
| Image topic check | Non-music images redirected; music images answered |
| 429 recovery | Single retry with 2-second backoff before friendly message |
| 403 visibility | Raw API error shown to user — never swallowed as a generic message |
| Page load (mobile, 4G) | < 3 seconds |
