# Project 3 — Similar Words Finder App

A semantic similarity search app that loads words from `myData.csv`, embeds them with **OpenAI Embeddings**, indexes them in **FAISS**, and returns the top matching terms for any user query.

## Files

- `Let's build Similar Words Finder Application/app.py` — Streamlit similarity search app.
- `Let's build Similar Words Finder Application/myData.csv` — Sample word dataset.
- `Let's build Similar Words Finder Application/requirements.txt` — Project dependencies.
- `Let's build Similar Words Finder Application/.env.example` — Safe environment variable template.
- `Text Embeddings Intro.ipynb` — Notebook comparing OpenAI and Hugging Face (`all-MiniLM-L6-v2`) text embeddings.

See also `../PROJECT 3 SUB/Embeddings Example using Python/` for an extra notebook (`Text Embeddings Example.ipynb`) demonstrating cached embeddings and cosine similarity.

## Setup & Run

```bash
cd "Let's build Similar Words Finder Application"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Create a local `.env` file with:

```env
OPENAI_API_KEY=YOUR_OPENAI_API_KEY_HERE
```

Run the app:

```bash
streamlit run app.py
```
