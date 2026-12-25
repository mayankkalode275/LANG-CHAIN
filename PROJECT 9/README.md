# Project 9 — Support Chatbot for Website

A Streamlit semantic search and website indexing tool that loads pages from an XML sitemap via **`SitemapLoader`**, splits them into overlapping chunks, generates **384-dimensional Hugging Face embeddings** (`all-MiniLM-L6-v2`), indexes them in a **Pinecone serverless vector index**, and returns the top relevant passages with source links.

![Support Chatbot for Website](./Support%20Chat%20Bot%20For%20Your%20Website%20-%20%20Project%209/Support%20Chat%20Bot%20For%20Website.PNG)

## Files

- `Support Chat Bot For Your Website -  Project 9/app.py` — Streamlit UI with sidebar credential inputs, index loader button, and result count slider (`1`–`5`).
- `Support Chat Bot For Your Website -  Project 9/utils.py` — Sitemap loading (`limit=5`), text splitting (`chunk_size=1000`, `chunk_overlap=200`), embedding creation, Pinecone index creation/upload, and similarity search.
- `Support Chat Bot For Your Website -  Project 9/constants.py` — Target `WEBSITE_URL`, `PINECONE_ENVIRONMENT`, and `PINECONE_INDEX` configuration (secrets removed).
- `Support Chat Bot For Your Website -  Project 9/requirements.txt` — Project dependencies.
- `Support Chat Bot For Your Website -  Project 9/Support Chat Bot For Website.PNG` — Architecture/reference image.

## Setup & Run

```bash
cd "Support Chat Bot For Your Website -  Project 9"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Enter your **Hugging Face API token** and **Pinecone API key** in the sidebar password fields, click **Load data to Pinecone** to index the configured sitemap, and then search using the main prompt input.
