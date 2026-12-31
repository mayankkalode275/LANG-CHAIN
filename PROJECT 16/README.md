# Project 16 — Code Review Analyst App

A **Streamlit** Python code review assistant powered by **Google Gemini** (`gemini-3.5-flash-lite`) and **LangChain Core**, providing line-by-line improvement suggestions with a downloadable review report.

## Features

- Upload any `.py` file (sample `code.py` included).
- Uses `SystemMessage` and `HumanMessage` to instruct Gemini to return line-by-line code review feedback.
- Renders review comments in Markdown and provides a timestamped `.txt` download link.

## Files

- `Code Review Analyst App - Source Code/app.py` — Streamlit UI, Gemini invocation, and base64 download helper.
- `Code Review Analyst App - Source Code/code.py` — Sample Python script for testing reviews.
- `Code Review Analyst App - Source Code/.env.example` — Safe environment variable template.
- `Code Review Analyst App - Source Code/requirements.txt` — Project dependencies.

## Environment Variables

```env
GOOGLE_API_KEY=""
GEMINI_API_KEY=""
```

## Setup & Run

```bash
cd "Code Review Analyst App - Source Code"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
