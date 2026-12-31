# Project 10 — Automatic Ticket Classification Tool

A multi-page **Streamlit** application that answers user support questions via **RAG (Pinecone + Hugging Face embeddings + OpenAI)** and classifies submitted support tickets into departments (**HR**, **IT**, **Transportation**) using a trained **scikit-learn SVM classifier** (`modelsvm.pk1`).

## Features

- **Main App (`app.py`):** Semantic policy lookup from Pinecone (`tickets` index) with OpenAI QA generation, plus one-click ticket classification and routing into session state.
- **Load Data Store (`pages/Load_Data_Store.py`):** Upload PDF policy manuals, chunk them, embed with `all-MiniLM-L6-v2`, and push to Pinecone.
- **Create ML Model (`pages/Create_ML_Model.py`):** Upload labeled CSV ticket data (`Tickets.csv`), generate embeddings, train and evaluate an SVM pipeline (`StandardScaler` + `SVC`), and save `modelsvm.pk1`.
- **Pending Tickets (`pages/Pending_tickets.py`):** Tabbed view showing queued tickets by department.

## Files

- `Automatic Ticket Classification Tool/app.py` — Main user support interface.
- `Automatic Ticket Classification Tool/user_utils.py` — Pinecone retrieval, QA chain, and SVM prediction helpers.
- `Automatic Ticket Classification Tool/pages/admin_utils.py` — PDF loading, chunking, Pinecone indexing, and ML dataset helpers.
- `Automatic Ticket Classification Tool/pages/Load_Data_Store.py` — Vector store ingestion page.
- `Automatic Ticket Classification Tool/pages/Create_ML_Model.py` — SVM classifier training/evaluation page.
- `Automatic Ticket Classification Tool/pages/Pending_tickets.py` — Department ticket queue viewer.
- `Automatic Ticket Classification Tool/Documents/` — Sample HR, IT, and Transportation policy manuals (`.pdf` and `.docx`).
- `Automatic Ticket Classification Tool/Tickets.csv` — Sample labeled ticket dataset.
- `Automatic Ticket Classification Tool/modelsvm.pk1` — Saved SVM classifier (used by `user_utils.py`).
- `Automatic Ticket Classification Tool/.env.example` — Safe environment variable template.
- `Automatic Ticket Classification Tool/requirements.txt` — Project dependencies.

## Environment Variables

```env
OPENAI_API_KEY=""
PINECONE_API_KEY=""
```

## Setup & Run

```bash
cd "Automatic Ticket Classification Tool"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
