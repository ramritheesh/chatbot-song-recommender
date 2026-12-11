# Emotion-Based Song Recommender Chatbot

**Flask** web application and CLI tool (`advanced_chatbot.py`) that scores user mood from text using rule-based keyword dictionaries across seven categories (`joy`, `sadness`, `anger`, `fear`, `analytical`, `confident`, `neutral`) and serves conversational replies and song recommendations over REST endpoints.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-REST%20%2B%20UI-000000?logo=flask&logoColor=white)
![Tests](https://img.shields.io/badge/Automated%20Tests-None-9CA3AF)

---

## Key Features

- **Rule-Based Emotion Scoring (`detect_emotion`):** Scores input text against six emotion keyword lists (`+2` for space-delimited token match, `+1` for substring match), defaulting to `"neutral"` when no keywords match.
- **Curated Multi-Mood Song Catalog:** Recommends up to 5 tracks sampled from a 49-song in-memory dictionary (7 songs per emotion across all 7 moods) and supports cross-catalog `/similarsongs` discovery.
- **Interactive Web UI & CLI Mode:** Serves a single-page HTML/CSS/JS chat interface from `GET /` and also runs interactively in the terminal via `--cli`.

---

## API Reference (`advanced_chatbot.py`)

| Method | Endpoint | Input | Output |
|---|---|---|---|
| `GET` | `/` | — | Embedded HTML/CSS/JS chat & song UI |
| `POST` | `/tone` | `{"text": "..."}` | `{success, tone, confidence}` (`0.8` fixed confidence) |
| `POST` | `/response` | `{"context": "...", "emotion": "..."}` | `{success, response, emotion}` |
| `POST` | `/songs` | `{"emotion": "..."}` or `{"message": "..."}` | `{success, emotion, songs, tag, status}` |
| `POST` | `/similarsongs` | `{"track_name": "...", "artist_name": "..."}` | `{success, similar_songs}` |
| `POST` | `/chat` | `{"message": "..."}` | Combined `{emotion, response, song_recommendation, status}` |
| `GET` | `/random-song` | — | Random track from a random emotion category |

---

## Project Structure

```text
chatbot-song-recommender/
├── advanced_chatbot.py      # Active Flask app, REST endpoints, embedded UI & CLI mode
├── templates/
│   └── index.html           # Standalone HTML template copy (not loaded by Flask)
└── cakechat-master/         # Vendored upstream Luka Labs CakeChat repo (unused by app)
```

---

## Running Locally

No root `requirements.txt` is currently present; install Flask and Flask-CORS directly:

```bash
git clone https://github.com/ramritheesh/chatbot-song-recommender.git
cd chatbot-song-recommender

python3 -m venv .venv
source .venv/bin/activate
pip install flask flask-cors
```

Start the web server (`http://127.0.0.1:5000`):
```bash
python3 advanced_chatbot.py
```

Or run in CLI mode:
```bash
python3 advanced_chatbot.py --cli
```

---

## Limitations & Engineering Notes

- **Rule-Based Classification & Static Catalog:** Emotion detection uses keyword/substring matching (so short substrings such as `"mad"` inside `"made"` can trigger false matches), `/tone` returns a fixed `0.8` confidence, `/response` selects from template replies without modeling conversation state, and recommendations sample from 49 hardcoded songs rather than Spotify/external APIs.
- **Unused Files in Repo:** `cakechat-master/` is an unmodified copy of Luka Labs' legacy Python 3.5 / TensorFlow 1.12 CakeChat repo and is never imported or called by `advanced_chatbot.py`. `templates/index.html` is likewise unused by Flask, which serves its HTML string inline.
- **Frontend Edge Case:** Clicking track cards whose song titles contain apostrophes (e.g., `"Can't Stop the Feeling"`) can fail inline `onclick` string quoting.
- **Testing & Hygiene:** `advanced_chatbot.py` runs with `debug=True`; no root `requirements.txt`, `.gitignore`, automated tests for `advanced_chatbot.py`, CI workflow, or root `LICENSE` is present (the `Apache-2.0` license inside `cakechat-master/` applies only to that vendored directory).

---

## Author

**Ram Ritheesh**
- GitHub: [github.com/ramritheesh](https://github.com/ramritheesh)
- LinkedIn: [linkedin.com/in/k-v-ram-ritheesh](https://www.linkedin.com/in/k-v-ram-ritheesh/)
