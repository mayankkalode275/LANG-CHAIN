# Project 1 — Simple Question Answering App

A minimal single-turn Question Answering web app built with **Streamlit**, **LangChain**, and **Google Gemini** (`gemini-3.5-flash-lite`), accompanied by an introductory notebook (`LLM+Intro.ipynb`) comparing Hugging Face and OpenAI LLM wrappers.

## Files

- `Lets' Build Simple Question Answering Application Final/app.py` — Streamlit Q&A application.
- `Lets' Build Simple Question Answering Application Final/requirements.txt` — Project dependencies.
- `Lets' Build Simple Question Answering Application Final/env-sample.txt` — Safe environment variable template.
- `Lets' Build Simple Question Answering Application Final/README.md` — Original Hugging Face Spaces config README (preserved).
- `LLM+Intro.ipynb` — Introductory notebook covering `HuggingFaceEndpoint` and `ChatOpenAI`.

## Setup & Run

```bash
cd "Lets' Build Simple Question Answering Application Final"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
pip install langchain-google-genai
```

Create a local `.env` file with:

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY_HERE
```

Run the app:

```bash
streamlit run app.py
```

> **Note:** `requirements.txt` currently lists `langchain-openai` instead of `langchain-google-genai`; install `langchain-google-genai` when running `app.py` in a fresh environment.
