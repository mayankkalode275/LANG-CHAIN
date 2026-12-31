# Project 15 — Customer Care Call Summary Alert

A **Streamlit** tool that transcribes uploaded `.mp3` call recordings using **OpenAI Whisper** (`base` model), summarizes them with **OpenAI**, and uses a **LangChain ReAct agent (`zero-shot-react-description`)** with **Zapier NLA** (`ZapierToolkit`) to send summary emails via Gmail.

## Files

- `Customer Care Call Summary Alert - Source Code/app.py` — Streamlit multi-file `.mp3` uploader and email trigger buttons.
- `Customer Care Call Summary Alert - Source Code/utils.py` — Whisper transcription, Zapier NLA toolkit setup, and ReAct agent execution (loads credentials via `python-dotenv`).
- `Customer Care Call Summary Alert - Source Code/Call Recordings/` — 2 sample `.mp3` recordings.
- `Customer Care Call Summary Alert - Source Code/.env.example` — Safe environment variable template.
- `Customer Care Call Summary Alert - Source Code/requirements.txt` — Project dependencies.

## Environment Variables

```env
OPENAI_API_KEY=""
ZAPIER_NLA_API_KEY=""
```

## Setup & Run

```bash
cd "Customer Care Call Summary Alert - Source Code"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
pip install python-dotenv
streamlit run app.py
```

> **Note:** `requirements.txt` does not list `python-dotenv`; install it so `utils.py` can load your local `.env` file. Also ensure `ffmpeg` is installed on your system for Whisper audio transcription.
