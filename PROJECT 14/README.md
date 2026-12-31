# Project 14 — Text-to-SQL Query Helper Tool

A **Jupyter Notebook** demonstrating how to convert plain-English data questions into SQL query snippets using **Hugging Face Transformers (`TinyLlama/TinyLlama-1.1B-Chat-v1.0`)**, **`HuggingFacePipeline`**, and **LangChain**.

## Files

- `Text_To_SQL_Query_Helper_Tool.ipynb` — Complete notebook setting up the Hugging Face login, text-generation pipeline, `PromptTemplate`, and `LLMChain`.
- `.env.example` — Safe environment variable template.

## Environment Variables

```env
HUGGINGFACEHUB_API_TOKEN=""
```

Set `HUGGINGFACEHUB_API_TOKEN` in your environment before running the Hugging Face login cell.

## Setup & Run

```bash
jupyter notebook Text_To_SQL_Query_Helper_Tool.ipynb
```

Install dependencies inside the notebook or your virtual environment:

```bash
pip install transformers langchain langchain-core langchain-huggingface huggingface-hub accelerate torch
```
