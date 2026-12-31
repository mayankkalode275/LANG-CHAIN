# Project 11 — Resume Screening Assistance App

A **Streamlit** HR assistant that ranks uploaded PDF resumes against a pasted job description using **Hugging Face embeddings (`all-MiniLM-L6-v2`)** and **Pinecone**, then summarizes the top matching resumes with **Google Gemini** (`gemini-3.5-flash-lite`).

## Features

- Upload multiple PDF resumes in one session (isolated via a generated `unique_id` metadata filter).
- Automatically creates a 384-dim Pinecone serverless index (`proj12`, `aws` / `us-east-1` / `cosine`) if missing.
- Returns top-$k$ matching resumes with similarity match scores and concise Gemini-generated summaries.

## Files

- `Resume Screening  Assistance Project - Source Code - Final/app.py` — Streamlit UI and orchestration.
- `Resume Screening  Assistance Project - Source Code - Final/utils.py` — PDF text extraction, embedding creation, Pinecone indexing/search, and Gemini summarization chain (LCEL).
- `Resume Screening  Assistance Project - Source Code - Final/Docs/` — Sample PDF resumes (7 files).
- `Resume Screening  Assistance Project - Source Code - Final/.env.example` — Safe environment variable template.
- `Resume Screening  Assistance Project - Source Code - Final/requirements.txt` — Project dependencies.

## Environment Variables

```env
GOOGLE_API_KEY=""
GEMINI_API_KEY=""
PINECONE_API_KEY=""
HUGGINGFACEHUB_API_TOKEN=""
```

## Setup & Run

```bash
cd "Resume Screening  Assistance Project - Source Code - Final"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
