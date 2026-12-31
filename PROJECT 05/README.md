# Project 5 — ChatGPT Clone

A conversational assistant built with **Streamlit**, **`streamlit-chat`**, **LangChain Classic**, and **Google Gemini** (`gemini-3.5-flash-lite`), demonstrating **`ConversationSummaryMemory`** inside a **`ConversationChain`**.

## Files

- `ChatGPT Clone - Source Code/app.py` — Streamlit chat UI with sidebar password API key input and a conversation summary button.
- `ChatGPT Clone - Source Code/requirements.txt` — Project dependencies.
- `Memory+Module.ipynb` — Notebook exploring `ConversationBufferMemory`, `ConversationBufferWindowMemory`, `ConversationSummaryMemory`, and `ConversationTokenBufferMemory`.

## Setup & Run

```bash
cd "ChatGPT Clone - Source Code"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Enter your Google Gemini API key in the sidebar password field at runtime.
