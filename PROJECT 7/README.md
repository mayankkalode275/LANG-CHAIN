# Project 7 — CSV Data Analysis App

An interactive Streamlit tool that uses LangChain's **`create_pandas_dataframe_agent`** with **Google Gemini** (`gemini-3.5-flash-lite`) to answer natural-language questions over uploaded CSV files (sample dataset `employees.csv` included).

## Files

- `CSV Data Analysis - Project 7/app.py` — Streamlit UI for uploading a CSV and submitting queries.
- `CSV Data Analysis - Project 7/utils.py` — `query_agent` helper using `create_pandas_dataframe_agent` and `handle_parsing_errors=True`.
- `CSV Data Analysis - Project 7/employees.csv` — Sample employee dataset.
- `CSV Data Analysis - Project 7/requirements.txt` — Project dependencies.
- `CSV Data Analysis - Project 7/.env.example` — Safe environment variable template.
- `Generic+Chains+Overview.ipynb` — Notebook covering `LLMChain` and `SimpleSequentialChain`.
- `Utility+Chains+Overview.ipynb` — Notebook covering `load_summarize_chain` and `LLMRequestsChain`.

## Setup & Run

```bash
cd "CSV Data Analysis - Project 7"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
pip install langchain-google-genai pandas
```

Create a local `.env` file with your Gemini API key (configured as `GOOGLE_API_KEY` for `ChatGoogleGenerativeAI` default lookup), then run:

```bash
streamlit run app.py
```

> **Security Note:** `utils.py` sets `allow_dangerous_code=True`, which allows the agent to execute generated Python code locally. Only run with trusted CSV files and queries.
