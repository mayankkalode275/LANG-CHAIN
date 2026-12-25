# Project 2 — Simple Conversational App (Gemini Chatbot)

A multi-turn conversational chatbot built with **Streamlit**, **LangChain Core**, and **Google Gemini** (`gemini-3.5-flash-lite`). Maintains session conversation history using `SystemMessage`, `HumanMessage`, and `AIMessage`.

## Files

- `Let's Build Simple Conversational Application/app.py` — Streamlit chatbot UI with session state, error rollback, and a Clear Chat sidebar button.
- `Let's Build Simple Conversational Application/requirements.txt` — Project dependencies.
- `Let's Build Simple Conversational Application/env-sample.txt` — Safe environment variable template.
- `Let's Build Simple Conversational Application/README.md` — Original Hugging Face Spaces config README (preserved).
- `Chat Model Intro.ipynb` — Introductory notebook demonstrating chat models and message roles.

## Setup & Run

```bash
cd "Let's Build Simple Conversational Application"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Create a local `.env` file with:

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY_HERE
```

Run the app:

```bash
streamlit run app.py
```
