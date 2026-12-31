# Project 12 — Email Generator App (Local LLaMA 2)

A **Streamlit** email drafting tool powered by a **quantized local LLaMA 2 7B Chat GGML model** executed on CPU via **`CTransformers`** and **LangChain**.

## Features

- Accepts email topic, sender name, recipient name, and writing style (`Formal`, `Appreciating`, `Not Satisfied`, `Neutral`).
- Runs fully offline/locally without paid API keys once the GGML model binary is downloaded.

## Files

- `Email Generator App - Source Code/app.py` — Streamlit UI, `PromptTemplate`, and `CTransformers` inference.
- `Email Generator App - Source Code/requirements.txt` — Project dependencies.

## Model Setup

> **Note:** Large local model binaries (`*.bin`, including `llama-2-7b-chat.ggmlv3.q8_0.bin`, ~6.8 GB) are intentionally excluded from Git via `.gitignore`.

Download `llama-2-7b-chat.ggmlv3.q8_0.bin` from `TheBloke/Llama-2-7B-Chat-GGML` on Hugging Face and place it inside `Email Generator App - Source Code/` before running the app (or let `CTransformers` fetch it on first run).

## Environment Variables

No API keys are required to run this project locally.

## Setup & Run

```bash
cd "Email Generator App - Source Code"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
