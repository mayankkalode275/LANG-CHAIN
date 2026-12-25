# Project 4 — Marketing Campaign App

A Streamlit app using **Few-Shot Prompting** (`FewShotPromptTemplate`) and **`LengthBasedExampleSelector`** with **Google Gemini** (`gemini-3.5-flash-lite`) to generate marketing copy tailored to different age-group personas (`Kid`, `Adult`, `senior Citizen`).

## Features

- Select task type: **Write a sales copy**, **Create a tweet**, or **Write a product description**.
- Select audience persona: **Kid**, **Adult**, or **senior Citizen**.
- Dynamic few-shot example selection based on prompt length.
- Word-limit slider control.

## Files

- `Marketing Campaign App - Project Source Code/app.py` — Main Streamlit application.
- `Marketing Campaign App - Project Source Code/requirements.txt` — Project dependencies.
- `Marketing Campaign App - Project Source Code/.env.example` — Safe environment variable template.

## Setup & Run

```bash
cd "Marketing Campaign App - Project Source Code"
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

> **Note:** `requirements.txt` currently omits `langchain-google-genai`; install it when running in a fresh environment.
