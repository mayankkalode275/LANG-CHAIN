# Project 8 — YouTube Script Writing Tool

A Streamlit app using modern **LangChain Expression Language (LCEL)** pipelines (`prompt | llm | StrOutputParser()`), **Google Gemini** (`gemini-3.5-flash-lite`), and **DuckDuckGo Search** (`DuckDuckGoSearchRun`) to generate a YouTube video title and duration-aware script grounded in live search results.

![YouTube Script Writing Tool](./Youtube%20Script%20Writing%20Tool%20-%20Source%20Code/Youtube.jpg)

## Files

- `Youtube Script Writing Tool - Source Code/app.py` — Streamlit UI with sidebar API key input, creativity slider, and expandable search results.
- `Youtube Script Writing Tool - Source Code/utils.py` — `generate_script` function chaining title generation, DuckDuckGo search, and script generation.
- `Youtube Script Writing Tool - Source Code/requirements.txt` — Project dependencies.
- `Youtube Script Writing Tool - Source Code/Youtube.jpg` — Sidebar visual asset.

## Setup & Run

```bash
cd "Youtube Script Writing Tool - Source Code"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Enter your Google Gemini API key in the sidebar password field at runtime.
