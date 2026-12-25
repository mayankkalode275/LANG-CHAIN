# Project 6 — MCQ Creator App (Jupyter Notebook)

A Jupyter Notebook pipeline that ingests PDF documents (`Docs/`), splits them into chunks, embeds them with **Hugging Face (`all-MiniLM-L6-v2`)**, stores them in **Pinecone**, retrieves relevant passages with a QA chain, and parses generated multiple-choice questions into structured JSON.

![MCQ Creator Architecture](./MCQ%20Creator%20App%20-%20Jupyter%20Notebook/mcq%20langchain.PNG)

## Files

- `MCQ Creator App - Jupyter Notebook/MCQ Creator.ipynb` — End-to-end MCQ generation notebook.
- `MCQ Creator App - Jupyter Notebook/Docs/Doc 1.pdf` — Sample PDF document 1.
- `MCQ Creator App - Jupyter Notebook/Docs/Doc 2.pdf` — Sample PDF document 2.
- `MCQ Creator App - Jupyter Notebook/mcq langchain.PNG` — Workflow diagram.

See also `../PROJECT 6 SUB DATA CONNECTION/Data Connections - Python Code/` for a companion notebook (`Data Connections - Overview.ipynb` and `Sample.txt`) covering `TextLoader`, `CharacterTextSplitter`, Chroma, and retrievers.

## Environment Variables

Set the required credentials in your environment before running the notebook:

```env
OPENAI_API_KEY=YOUR_OPENAI_API_KEY_HERE
HUGGINGFACEHUB_API_TOKEN=YOUR_HUGGINGFACEHUB_API_TOKEN_HERE
PINECONE_API_KEY=YOUR_PINECONE_API_KEY_HERE
```

## Run

```bash
cd "MCQ Creator App - Jupyter Notebook"
jupyter notebook "MCQ Creator.ipynb"
```
