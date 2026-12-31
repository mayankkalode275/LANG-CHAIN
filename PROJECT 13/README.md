# Project 13 — Invoice Extraction Bot

A **Streamlit** utility that extracts structured fields (invoice number, description, quantity, date, unit price, amount, total, email, phone number, address) from uploaded PDF invoices using **LangChain** and **OpenAI** (with optional commented **Replicate / LLaMA 2** example), exporting the results as a downloadable CSV.

## Features

- Supports uploading multiple PDF invoices simultaneously.
- Uses `pypdf` for text extraction and `PromptTemplate` + `OpenAI` for structured field extraction.
- Displays the extracted Pandas DataFrame preview and provides a CSV download button (`benchmark-tools.csv`).

## Files

- `Project 13 - Invoice Extraction Bot - Source Code/app.py` — Streamlit upload, preview, and CSV download interface.
- `Project 13 - Invoice Extraction Bot - Source Code/utils.py` — PDF parsing, LLM prompt extraction, and DataFrame aggregation.
- `Project 13 - Invoice Extraction Bot - Source Code/Invoice/` — 3 sample PDF invoices.
- `Project 13 - Invoice Extraction Bot - Source Code/.env.example` — Safe environment variable template.
- `Project 13 - Invoice Extraction Bot - Source Code/requirements.txt` — Project dependencies.

## Environment Variables

```env
REPLICATE_API_TOKEN=""
OPENAI_API_KEY=""
```

## Setup & Run

```bash
cd "Project 13 - Invoice Extraction Bot - Source Code"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
