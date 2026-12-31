# LangChain Projects (Projects 1–16)

A curated collection of **16 hands-on LangChain projects** and companion Jupyter notebooks exploring modern LLM application development — progressing from basic question answering and chat models to embeddings, vector databases, few-shot prompting, conversational memory, RAG workflows, DataFrame agents, web search chains, website support chatbots, ticket classification, resume screening, local quantized LLaMA 2 inference, invoice extraction, text-to-SQL pipelines, call summarization with Whisper + Zapier, and automated Python code review.

![Projects](https://img.shields.io/badge/Projects-16-2ea44f?style=flat-square)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-LCEL%20%26%20Chains-1C3C3C?style=flat-square)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20Apps-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google%20Gemini-ChatGoogleGenerativeAI-4285F4?style=flat-square&logo=google&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-Embeddings%20%26%20LLMs-412991?style=flat-square&logo=openai&logoColor=white)
![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Embeddings%20%26%20Endpoints-FFD21E?style=flat-square&logo=huggingface&logoColor=black)
![Pinecone](https://img.shields.io/badge/Pinecone-Vector%20DB-000000?style=flat-square)
![FAISS](https://img.shields.io/badge/FAISS-Similarity%20Search-00599C?style=flat-square)
![DuckDuckGo](https://img.shields.io/badge/DuckDuckGo-Search%20Tool-DE5833?style=flat-square&logo=duckduckgo&logoColor=white)


---

## Table of Contents

1. [About the Repository](#about-the-repository)
2. [Project Overview](#project-overview)
3. [Technology Stack](#technology-stack)
4. [Concepts Learned](#concepts-learned)
5. [Repository Structure](#repository-structure)
6. [Installation and Setup](#installation-and-setup)
7. [Environment Configuration](#environment-configuration)
8. [Running Individual Projects](#running-individual-projects)
9. [Project Documentation](#project-documentation)
10. [Learning Outcomes](#learning-outcomes)
11. [Future Improvements](#future-improvements)
12. [Security Guidelines](#security-guidelines)
13. [Author and Acknowledgements](#author-and-acknowledgements)

---

## About the Repository

This repository documents my practical journey learning **LangChain** and building LLM-powered applications with **Streamlit** and **Jupyter Notebooks**. Each project isolates a core building block of modern AI engineering and turns it into a working demo:

1. **Foundations (Projects 1–2):** Calling LLMs and chat models with system, human, and AI message history.
2. **Semantic Representation & Prompting (Projects 3–4):** Generating text embeddings, running similarity search with FAISS, and steering model tone using few-shot prompt templates and example selectors.
3. **State & Memory (Project 5):** Maintaining coherent multi-turn conversations with summary memory.
4. **Data Ingestion & Retrieval (Project 6):** Loading PDFs and text files, chunking documents, indexing embeddings into Pinecone and Chroma, and structuring LLM outputs as JSON.
5. **Agents, LCEL & External Tools (Projects 7–9):** Querying CSV datasets with a Pandas DataFrame agent, chaining DuckDuckGo search into content generation with LCEL, and building a sitemap-powered website support retriever with Pinecone and Hugging Face embeddings.
6. **Applied AI Systems & Local LLMs (Projects 10–16):** Building multi-page ticket classification (Pinecone RAG + SVM), metadata-filtered resume screening, offline CPU email generation with quantized LLaMA 2 (`CTransformers`), batch PDF invoice extraction, TinyLlama text-to-SQL notebooks, Whisper + Zapier NLA call summary alerts, and Gemini-powered Python code review.

Two supplementary learning folders (`PROJECT 3 SUB` inside `PROJECT 03/` and `PROJECT 6 SUB DATA CONNECTION` inside `PROJECT 06/`) are also preserved because they contain standalone notebooks and sample data supporting Projects 3 and 6.

---

## Project Overview

| No. | Project Name | Description | Technologies | Key Concepts |
|---|---|---|---|---|
| 1 | [Simple Question Answering App](./PROJECT%2001/) | Web app for single-turn Q&A powered by Google Gemini, with a companion LLM intro notebook. | Python, Streamlit, LangChain, Google Gemini, `python-dotenv` | LLM invocation, `@st.cache_resource`, `.env` configuration |
| 2 | [Simple Conversational App](./PROJECT%2002/) | Multi-turn Gemini chatbot with persistent session history and chat reset controls. | Python, Streamlit, LangChain Core, Google Gemini | `SystemMessage`, `HumanMessage`, `AIMessage`, chat state management |
| 3 | [Similar Words Finder App](./PROJECT%2003/) | Semantic word similarity search over a CSV vocabulary list (`myData.csv`), plus [embedding examples](./PROJECT%2003/PROJECT%203%20SUB/). | Python, Streamlit, LangChain, OpenAI Embeddings, FAISS | Document loading (`CSVLoader`), vector embeddings, FAISS similarity search |
| 4 | [Marketing Campaign App](./PROJECT%2004/) | Generates persona-targeted marketing copy (sales copy, tweets, product descriptions) tailored to age groups. | Python, Streamlit, LangChain Core, Google Gemini | `PromptTemplate`, `FewShotPromptTemplate`, `LengthBasedExampleSelector` |
| 5 | [ChatGPT Clone](./PROJECT%2005/) | Conversational assistant with summarized memory and a sidebar option to inspect the conversation summary. | Python, Streamlit, `streamlit-chat`, LangChain Classic, Google Gemini | `ConversationChain`, `ConversationSummaryMemory`, buffer/window memory exploration |
| 6 | [MCQ Creator App](./PROJECT%2006/) | Notebook pipeline loading PDFs into Pinecone to answer questions and extract structured JSON MCQs, plus [data connections](./PROJECT%2006/PROJECT%206%20SUB%20DATA%20CONNECTION/). | Python, Jupyter, LangChain, Hugging Face, Pinecone, OpenAI, Chroma (sub) | `PyPDFDirectoryLoader`, `RecursiveCharacterTextSplitter`, RAG QA chain, structured output parsing |
| 7 | [CSV Data Analysis App](./PROJECT%2007/) | Interactive CSV uploader allowing natural-language analysis over tabular data (includes `employees.csv`). | Python, Streamlit, LangChain Experimental, Pandas, Google Gemini | `create_pandas_dataframe_agent`, parsing error handling, generic & utility chains |
| 8 | [YouTube Script Writing Tool](./PROJECT%2008/) | Generates a YouTube video title and duration-aware script grounded in live DuckDuckGo search results. | Python, Streamlit, LangChain Core/Community, Google Gemini, DuckDuckGo | LCEL pipe syntax (`\|`), `StrOutputParser`, `DuckDuckGoSearchRun`, sequential generation |
| 9 | [Website Support Chatbot](./PROJECT%2009/) | Indexes website sitemap content into Pinecone using Hugging Face embeddings for semantic Q&A retrieval. | Python, Streamlit, LangChain, Hugging Face, Pinecone, BeautifulSoup/lxml | `SitemapLoader`, chunking, serverless Pinecone index, semantic document retrieval |
| 10 | [Automatic Ticket Classification Tool](./PROJECT%2010/) | Multi-page support app combining Pinecone RAG Q&A with a trained SVM ticket classifier (HR, IT, Transportation). | Python, Streamlit, LangChain, OpenAI, Pinecone, Hugging Face, scikit-learn, `joblib` | Multi-page Streamlit app, RAG QA chain, SVM classification (`modelsvm.pk1`) |
| 11 | [Resume Screening Assistance App](./PROJECT%2011/) | Ranks uploaded PDF resumes against a job description in Pinecone and summarizes top matches with Gemini. | Python, Streamlit, LangChain, Google Gemini, Pinecone, Hugging Face, `pypdf` | Metadata-filtered vector search (`unique_id`), LCEL summarization |
| 12 | [Email Generator App (Local LLaMA 2)](./PROJECT%2012/) | Offline email drafting app running quantized LLaMA 2 7B Chat GGML locally on CPU. | Python, Streamlit, LangChain, `CTransformers` | Local quantized LLM inference, `PromptTemplate` (model `.bin` excluded from Git) |
| 13 | [Invoice Extraction Bot](./PROJECT%2013/) | Extracts structured fields from multiple PDF invoices and exports them as a downloadable CSV. | Python, Streamlit, LangChain, OpenAI, `pypdf`, Pandas, Replicate (optional example) | Structured data extraction, multi-PDF batch processing, CSV export |
| 14 | [Text-to-SQL Query Helper Tool](./PROJECT%2014/) | Notebook converting natural-language questions into SQL snippets with TinyLlama. | Python, Jupyter, LangChain, Hugging Face Transformers, PyTorch, `accelerate` | `HuggingFacePipeline`, `PromptTemplate`, `LLMChain` |
| 15 | [Customer Care Call Summary Alert](./PROJECT%2015/) | Transcribes `.mp3` call recordings with Whisper and sends email summaries via Zapier NLA. | Python, Streamlit, LangChain, OpenAI Whisper, OpenAI, Zapier NLA | Speech-to-text transcription, ReAct agent (`zero-shot-react-description`), Zapier toolkit |
| 16 | [Code Review Analyst App](./PROJECT%2016/) | Reviews uploaded Python files line-by-line with Gemini and provides a downloadable `.txt` report. | Python, Streamlit, LangChain Core, Google Gemini | `SystemMessage`/`HumanMessage`, downloadable review export |

---

## Technology Stack

| Category | Technologies Used |
|---|---|
| **Language** | Python 3.10+ |
| **LLM Frameworks & UI** | LangChain (`langchain`, `langchain-core`, `langchain-community`, `langchain-classic`, `langchain-experimental`, `langchain-text-splitters`), Streamlit, `streamlit-chat`, Jupyter Notebook |
| **LLM Providers & Local Models** | Google Gemini (`langchain-google-genai`), OpenAI (`langchain-openai`, `openai`), Hugging Face (`langchain-huggingface`, `transformers`, `sentence-transformers`, `accelerate`, `torch`), Local GGML (`ctransformers`), Replicate (`replicate`, optional commented example in Project 13) |
| **Vector Databases & Search** | Pinecone (`pinecone`, `langchain-pinecone`), FAISS (`faiss-cpu`), Chroma (`langchain-chroma` in `PROJECT 06/PROJECT 6 SUB DATA CONNECTION`) |
| **External Tools & Speech** | DuckDuckGo Search (`duckduckgo-search`, `DuckDuckGoSearchRun`), Zapier NLA (`ZapierNLAWrapper`, `ZapierToolkit`), OpenAI Whisper (`openai-whisper`, `ffmpeg-python`) |
| **ML, Data & Document Processing** | scikit-learn, `joblib`, Pandas, `pypdf`, `python-dotenv`, `tiktoken`, `tabulate`, `beautifulsoup4`, `lxml`, `nest-asyncio` |

---

## Concepts Learned

- **LLM & Chat Model Integration:** Invoking hosted models through LangChain wrappers (`ChatGoogleGenerativeAI`, `ChatOpenAI`, `HuggingFaceEndpoint`).
- **Prompt Engineering:** Designing reusable `PromptTemplate` instances and dynamic `FewShotPromptTemplate` prompts with `LengthBasedExampleSelector`.
- **Message Roles & Conversation History:** Structuring multi-turn conversations with `SystemMessage`, `HumanMessage`, and `AIMessage`.
- **Conversational Memory:** Comparing `ConversationBufferMemory`, `ConversationBufferWindowMemory`, `ConversationSummaryMemory`, and `ConversationTokenBufferMemory`.
- **Chains & LCEL:** Moving from legacy `LLMChain` / `SimpleSequentialChain` / `load_summarize_chain` patterns to modern LCEL pipelines (`prompt | llm | StrOutputParser()`).
- **Document Loading & Splitting:** Ingesting CSVs (`CSVLoader`), PDFs (`PyPDFDirectoryLoader`), plain text (`TextLoader`), and website sitemaps (`SitemapLoader`), then chunking with `RecursiveCharacterTextSplitter` and `CharacterTextSplitter`.
- **Embeddings & Vector Stores:** Encoding text into dense vectors using `OpenAIEmbeddings` and `HuggingFaceEmbeddings` (`all-MiniLM-L6-v2`, 384 dimensions) and querying with FAISS, Chroma, and Pinecone serverless indexes.
- **Retrieval & QA Pipelines:** Fetching top-$k$ similar chunks and feeding them into QA chains and structured output parsers (JSON extraction).
- **Agents & External Tools:** Using `create_pandas_dataframe_agent` to inspect uploaded CSV files, `DuckDuckGoSearchRun` to ground script generation with live web search results, and a `zero-shot-react-description` ReAct agent with `ZapierToolkit` to send email alerts.
- **Hybrid ML + RAG & Metadata Filtering:** Combining Pinecone semantic retrieval with a trained scikit-learn SVM classifier (`modelsvm.pk1`) in Project 10, and isolating multi-user uploads with metadata filters (`unique_id`) in Project 11.
- **Local Quantized Inference & Open-Source Pipelines:** Running LLaMA 2 7B Chat GGML locally on CPU via `CTransformers` (Project 12) and wrapping `TinyLlama/TinyLlama-1.1B-Chat-v1.0` inside `HuggingFacePipeline` (Project 14).
- **Audio Transcription & Structured Extraction:** Transcribing `.mp3` recordings with OpenAI Whisper (Project 15), batch-extracting invoice fields to CSV (Project 13), and exporting downloadable Python code review reports (Project 16).
- **Interactive App Development:** Building single-page and multi-page web interfaces with Streamlit widgets, tabs, session state, resource caching, file uploaders, and sidebars.

---

## Repository Structure

```text
LANG CHAIN PROJECTS/
├── .gitignore
├── .env.example
├── README.md
│
├── PROJECT 01/
│   ├── README.md
│   ├── LLM+Intro.ipynb
│   └── Lets' Build Simple Question Answering Application Final/
│       ├── app.py
│       ├── env-sample.txt
│       ├── README.md
│       └── requirements.txt
│
├── PROJECT 02/
│   ├── README.md
│   ├── Chat Model Intro.ipynb
│   └── Let's Build Simple Conversational Application/
│       ├── app.py
│       ├── env-sample.txt
│       ├── README.md
│       └── requirements.txt
│
├── PROJECT 03/
│   ├── README.md
│   ├── Text Embeddings Intro.ipynb
│   ├── Let's build Similar Words Finder Application/
│   │   ├── .env.example
│   │   ├── app.py
│   │   ├── myData.csv
│   │   └── requirements.txt
│   └── PROJECT 3 SUB/
│       └── Embeddings Example using Python/
│           ├── Data.xlsx
│           ├── Text Embeddings Example.ipynb
│           └── word_embeddings.csv
│
├── PROJECT 04/
│   ├── README.md
│   └── Marketing Campaign App - Project Source Code/
│       ├── .env.example
│       ├── app.py
│       └── requirements.txt
│
├── PROJECT 05/
│   ├── README.md
│   ├── Memory+Module.ipynb
│   └── ChatGPT Clone - Source Code/
│       ├── app.py
│       └── requirements.txt
│
├── PROJECT 06/
│   ├── README.md
│   ├── MCQ Creator App - Jupyter Notebook/
│   │   ├── Docs/
│   │   │   ├── Doc 1.pdf
│   │   │   └── Doc 2.pdf
│   │   ├── MCQ Creator.ipynb
│   │   └── mcq langchain.PNG
│   └── PROJECT 6 SUB DATA CONNECTION/
│       └── Data Connections - Python Code/
│           ├── Data Connections - Overview.ipynb
│           └── Sample.txt
│
├── PROJECT 07/
│   ├── README.md
│   ├── Generic+Chains+Overview.ipynb
│   ├── Utility+Chains+Overview.ipynb
│   └── CSV Data Analysis - Project 7/
│       ├── .env.example
│       ├── app.py
│       ├── employees.csv
│       ├── requirements.txt
│       └── utils.py
│
├── PROJECT 08/
│   ├── README.md
│   └── Youtube Script Writing Tool - Source Code/
│       ├── app.py
│       ├── requirements.txt
│       ├── utils.py
│       └── Youtube.jpg
│
├── PROJECT 09/
│   ├── README.md
│   └── Support Chat Bot For Your Website -  Project 9/
│       ├── app.py
│       ├── constants.py
│       ├── requirements.txt
│       ├── Support Chat Bot For Website.PNG
│       └── utils.py
│
├── PROJECT 10/
│   ├── README.md
│   └── Automatic Ticket Classification Tool/
│       ├── .env.example
│       ├── app.py
│       ├── modelsvm.pk1
│       ├── requirements.txt
│       ├── Tickets.csv
│       ├── user_utils.py
│       ├── Documents/
│       │   ├── HR Policy Manual.docx
│       │   ├── HR Policy Manual.pdf
│       │   ├── IT Department Policy Manual.docx
│       │   ├── IT Department Policy Manual.pdf
│       │   ├── Tranportation Policy Manual.docx
│       │   └── Tranportation Policy Manual.pdf
│       └── pages/
│           ├── admin_utils.py
│           ├── Create_ML_Model.py
│           ├── Load_Data_Store.py
│           └── Pending_tickets.py
│
├── PROJECT 11/
│   ├── README.md
│   └── Resume Screening  Assistance Project - Source Code - Final/
│       ├── .env.example
│       ├── app.py
│       ├── requirements.txt
│       ├── utils.py
│       └── Docs/
│           ├── embedded-software-engineer-resume-example.pdf
│           ├── java-programmer-resume-example.pdf
│           ├── principal-software-engineer-resume-example.pdf
│           ├── python-developer-resume-example.pdf
│           ├── security-engineer-resume-example.pdf
│           ├── senior-programmer-resume-example.pdf
│           └── software-engineer-iii-front-end-resume-example.pdf
│
├── PROJECT 12/
│   ├── README.md
│   └── Email Generator App - Source Code/
│       ├── app.py
│       └── requirements.txt
│
├── PROJECT 13/
│   ├── README.md
│   └── Project 13 - Invoice Extraction Bot - Source Code/
│       ├── .env.example
│       ├── app.py
│       ├── requirements.txt
│       ├── utils.py
│       └── Invoice/
│           ├── invoice_1001329.pdf
│           ├── invoice_2001321.pdf
│           └── invoice_3452334.pdf
│
├── PROJECT 14/
│   ├── .env.example
│   ├── README.md
│   └── Text_To_SQL_Query_Helper_Tool.ipynb
│
├── PROJECT 15/
│   ├── README.md
│   └── Customer Care Call Summary Alert - Source Code/
│       ├── .env.example
│       ├── app.py
│       ├── requirements.txt
│       ├── utils.py
│       └── Call Recordings/
│           ├── Call Recording 1.mp3
│           └── Call Recording 2.mp3
│
└── PROJECT 16/
    ├── README.md
    └── Code Review Analyst App - Source Code/
        ├── .env.example
        ├── app.py
        ├── code.py
        └── requirements.txt
```

> Local secret files (`.env` in Projects 01, 03, 04, 07, 10, 11, 13, 16; `PROJECT 02/.../env`), large local model binaries (`PROJECT 12/.../llama-2-7b-chat.ggmlv3.q8_0.bin`), `__pycache__/`, and editor/runtime metadata are excluded by `.gitignore` and are not committed to Git.

---

## Installation and Setup

1. **Clone the repository:**

   ```bash
   git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   cd YOUR_REPO_NAME
   ```

2. **Navigate into the project folder you want to run:**

   ```bash
   cd "PROJECT 01/Lets' Build Simple Question Answering Application Final"
   ```

3. **Create a virtual environment:**

   ```bash
   python -m venv venv
   ```

4. **Activate the virtual environment:**

   - **Windows (PowerShell / CMD):**

     ```bash
     venv\Scripts\activate
     ```

   - **macOS / Linux:**

     ```bash
     source venv/bin/activate
     ```

5. **Install project dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

Each project has its own `requirements.txt` and may require different packages and API keys. Using a separate virtual environment per project helps avoid dependency version conflicts.

---

## Environment Configuration

For projects that load credentials via `python-dotenv`, create a local `.env` file inside that project's app directory (or copy from the root [`.env.example`](./.env.example)).

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY_HERE
GOOGLE_API_KEY=YOUR_GOOGLE_API_KEY_HERE
OPENAI_API_KEY=YOUR_OPENAI_API_KEY_HERE
HUGGINGFACEHUB_API_TOKEN=YOUR_HUGGINGFACEHUB_API_TOKEN_HERE
PINECONE_API_KEY=YOUR_PINECONE_API_KEY_HERE
REPLICATE_API_TOKEN=YOUR_REPLICATE_API_TOKEN_HERE
ZAPIER_NLA_API_KEY=YOUR_ZAPIER_NLA_API_KEY_HERE
```

Only set the keys required by the project you are running:

| Project | Required Credentials | How Credentials Are Supplied |
|---|---|---|
| Project 1 | `GEMINI_API_KEY` | `.env` file |
| Project 2 | `GEMINI_API_KEY` | `.env` file (app also supports legacy local `env` file) |
| Project 3 | `OPENAI_API_KEY` | `.env` file |
| Project 4 | `GEMINI_API_KEY` | `.env` file |
| Project 5 | Gemini API key | Entered in Streamlit sidebar (`type="password"`) |
| Project 6 | `OPENAI_API_KEY`, `HUGGINGFACEHUB_API_TOKEN`, `PINECONE_API_KEY` | Environment variables (`os.getenv(...)`) |
| Project 7 | `GOOGLE_API_KEY` / Gemini API key | `.env` file |
| Project 8 | Gemini API key | Entered in Streamlit sidebar (`type="password"`) |
| Project 9 | Hugging Face token & Pinecone API key | Entered in Streamlit sidebar (`type="password"`) |
| Project 10 | `OPENAI_API_KEY`, `PINECONE_API_KEY` | `.env` file |
| Project 11 | `GOOGLE_API_KEY` (or `GEMINI_API_KEY`), `PINECONE_API_KEY`, `HUGGINGFACEHUB_API_TOKEN` | `.env` file |
| Project 12 | None (runs local LLaMA 2 GGML model) | Local `.bin` model file placed in app directory |
| Project 13 | `OPENAI_API_KEY` (`REPLICATE_API_TOKEN` optional for commented LLaMA 2 example) | `.env` file |
| Project 14 | `HUGGINGFACEHUB_API_TOKEN` | Environment variable (`os.getenv(...)`) |
| Project 15 | `OPENAI_API_KEY`, `ZAPIER_NLA_API_KEY` | `.env` file |
| Project 16 | `GOOGLE_API_KEY` (or `GEMINI_API_KEY`) | `.env` file |

> **Never commit real `.env` files or API keys to Git.**

---

## Running Individual Projects

Run the commands below from the repository root (after activating your virtual environment and configuring the required API keys):

```bash
# Project 1 — Simple Question Answering App
cd "PROJECT 01/Lets' Build Simple Question Answering Application Final"
streamlit run app.py

# Project 2 — Simple Conversational App (Gemini Chatbot)
cd "PROJECT 02/Let's Build Simple Conversational Application"
streamlit run app.py

# Project 3 — Similar Words Finder App
cd "PROJECT 03/Let's build Similar Words Finder Application"
streamlit run app.py

# Project 4 — Marketing Campaign App
cd "PROJECT 04/Marketing Campaign App - Project Source Code"
streamlit run app.py

# Project 5 — ChatGPT Clone
cd "PROJECT 05/ChatGPT Clone - Source Code"
streamlit run app.py

# Project 6 — MCQ Creator App (Jupyter Notebook)
cd "PROJECT 06/MCQ Creator App - Jupyter Notebook"
jupyter notebook "MCQ Creator.ipynb"

# Project 7 — CSV Data Analysis App
cd "PROJECT 07/CSV Data Analysis - Project 7"
streamlit run app.py

# Project 8 — YouTube Script Writing Tool
cd "PROJECT 08/Youtube Script Writing Tool - Source Code"
streamlit run app.py

# Project 9 — Website Support Chatbot
cd "PROJECT 09/Support Chat Bot For Your Website -  Project 9"
streamlit run app.py

# Project 10 — Automatic Ticket Classification Tool
cd "PROJECT 10/Automatic Ticket Classification Tool"
streamlit run app.py

# Project 11 — Resume Screening Assistance App
cd "PROJECT 11/Resume Screening  Assistance Project - Source Code - Final"
streamlit run app.py

# Project 12 — Email Generator App (Local LLaMA 2)
cd "PROJECT 12/Email Generator App - Source Code"
streamlit run app.py

# Project 13 — Invoice Extraction Bot
cd "PROJECT 13/Project 13 - Invoice Extraction Bot - Source Code"
streamlit run app.py

# Project 14 — Text-to-SQL Query Helper Tool (Jupyter Notebook)
cd "PROJECT 14"
jupyter notebook Text_To_SQL_Query_Helper_Tool.ipynb

# Project 15 — Customer Care Call Summary Alert
cd "PROJECT 15/Customer Care Call Summary Alert - Source Code"
streamlit run app.py

# Project 16 — Code Review Analyst App
cd "PROJECT 16/Code Review Analyst App - Source Code"
streamlit run app.py
```

---

## Project Documentation

### Project 1 — Simple Question Answering App

- **Folder:** [`PROJECT 01/`](./PROJECT%2001/) | [Project README](./PROJECT%2001/README.md)
- **Objective:** Provide a minimal Streamlit interface where users ask any question and receive a direct response from Google Gemini.
- **Problem it solves:** Demonstrates the simplest end-to-end pattern for integrating an LLM into a web UI without managing raw REST requests.
- **Main features:** Cached model initialization (`@st.cache_resource`), input validation, loading spinner, error handling, and `.env` loading.
- **Technologies:** Python, Streamlit, `langchain-google-genai`, `python-dotenv`. Companion notebook (`LLM+Intro.ipynb`) also explores `HuggingFaceEndpoint` and `ChatOpenAI`.
- **How it works:** Loads `GEMINI_API_KEY`, initializes `ChatGoogleGenerativeAI` (`gemini-3.5-flash-lite`), invokes the model with the user's prompt, and displays `response.content`.
- **Setup note:** `requirements.txt` currently lists `langchain-openai` instead of `langchain-google-genai`; install `langchain-google-genai` if running `app.py` in a fresh environment.

### Project 2 — Simple Conversational App (Gemini Chatbot)

- **Folder:** [`PROJECT 02/`](./PROJECT%2002/) | [Project README](./PROJECT%2002/README.md)
- **Objective:** Build a multi-turn chat assistant that remembers previous messages within the current session.
- **Problem it solves:** Single-turn Q&A loses context on follow-up questions; this app maintains a structured message list across turns.
- **Main features:** Chat-style UI (`st.chat_message` / `st.chat_input`), system prompt instructions, rollback on failed API call, response content normalization, and a sidebar **Clear Chat** button.
- **Technologies:** Python, Streamlit, `langchain`, `langchain-core`, `langchain-google-genai`, `python-dotenv`. Companion notebook: `Chat Model Intro.ipynb`.
- **How it works:** Stores a list of `SystemMessage`, `HumanMessage`, and `AIMessage` objects in `st.session_state.sessionMessages` and passes the full history on each `chat.invoke(...)` call.

### Project 3 — Similar Words Finder App

- **Folder:** [`PROJECT 03/`](./PROJECT%2003/) | [Project README](./PROJECT%2003/README.md) | Supplementary: [`PROJECT 3 SUB/`](./PROJECT%2003/PROJECT%203%20SUB/)
- **Objective:** Accept a user query and return the most semantically similar items from `myData.csv`.
- **Problem it solves:** Keyword search misses conceptually related terms; embedding-based vector search captures semantic similarity.
- **Main features:** CSV ingestion via `CSVLoader`, embedding generation with `OpenAIEmbeddings`, in-memory FAISS indexing, and top-match retrieval.
- **Technologies:** Python, Streamlit, `langchain`, `langchain-openai`, `langchain-community`, `faiss-cpu`, `openai`, `tiktoken`, `python-dotenv`.
- **How it works:** Loads words from `myData.csv`, embeds them into vectors, indexes them in FAISS, and runs `db.similarity_search(user_input)` when submitted.
- **Supplementary materials:** `Text Embeddings Intro.ipynb` compares OpenAI and Hugging Face (`all-MiniLM-L6-v2`) embeddings. `PROJECT 03/PROJECT 3 SUB/Embeddings Example using Python/` demonstrates reading `Data.xlsx`, caching vectors in `word_embeddings.csv`, and computing cosine similarity.

### Project 4 — Marketing Campaign App

- **Folder:** [`PROJECT 04/`](./PROJECT%2004/) | [Project README](./PROJECT%2004/README.md)
- **Objective:** Generate tailored marketing copy adjusted to both a selected task and a target audience age group.
- **Problem it solves:** Generic prompts produce inconsistent tone; few-shot prompting with dynamic example selection steers style reliably.
- **Main features:** Task selector (`Write a sales copy`, `Create a tweet`, `Write a product description`), age-group persona selector (`Kid`, `Adult`, `senior Citizen`), word-limit slider, and length-based example selection.
- **Technologies:** Python, Streamlit, `langchain-core`, `langchain-google-genai`, `python-dotenv`.
- **How it works:** Builds a `FewShotPromptTemplate` backed by `LengthBasedExampleSelector(max_length=200)` and invokes `ChatGoogleGenerativeAI` (`gemini-3.5-flash-lite`, `temperature=0.9`).
- **Setup note:** `requirements.txt` currently omits `langchain-google-genai`; install it if setting up a fresh environment.

### Project 5 — ChatGPT Clone

- **Folder:** [`PROJECT 05/`](./PROJECT%2005/) | [Project README](./PROJECT%2005/README.md)
- **Objective:** Provide a ChatGPT-style interface using summarized conversation memory instead of replaying raw full history.
- **Problem it solves:** Long chat histories grow token usage quickly; `ConversationSummaryMemory` condenses past turns into a running summary.
- **Main features:** Sidebar password input for the API key, `streamlit-chat` message bubbles, form submission clearing, and a **Summarise the conversation** button displaying `memory.buffer`.
- **Technologies:** Python, Streamlit, `streamlit-chat`, `langchain`, `langchain-classic`, `langchain-google-genai`.
- **How it works:** Initializes `ConversationChain` with `ConversationSummaryMemory(llm=llm)` and `ChatGoogleGenerativeAI` (`gemini-3.5-flash-lite`, `temperature=0`). Companion notebook `Memory+Module.ipynb` demonstrates Buffer, Buffer Window, Summary, and Token Buffer memory types.

### Project 6 — MCQ Creator App (Jupyter Notebook)

- **Folder:** [`PROJECT 06/`](./PROJECT%2006/) | [Project README](./PROJECT%2006/README.md) | Supplementary: [`PROJECT 6 SUB DATA CONNECTION/`](./PROJECT%2006/PROJECT%206%20SUB%20DATA%20CONNECTION/)
- **Objective:** Load PDF documents into a Pinecone vector store, retrieve relevant context, generate answers, and format multiple-choice questions as structured JSON.
- **Problem it solves:** Automates creating quiz questions grounded in private reference PDFs (`Docs/Doc 1.pdf`, `Docs/Doc 2.pdf`).
- **Main features:** Directory PDF loading, recursive chunking (`chunk_size=1000`, `chunk_overlap=20`), Hugging Face embeddings (`all-MiniLM-L6-v2`, 384 dimensions), Pinecone serverless indexing, QA chain retrieval, and regex/JSON output parsing.
- **Technologies:** Python, Jupyter Notebook, LangChain, `pinecone`, `langchain-huggingface`, `langchain-openai`, `langchain-classic`, `pypdf`.
- **Supplementary materials:** `PROJECT 06/PROJECT 6 SUB DATA CONNECTION/Data Connections - Python Code/` (`Data Connections - Overview.ipynb` and `Sample.txt`) demonstrates `TextLoader`, `CharacterTextSplitter`, Chroma vector storage, and retriever configuration (`search_kwargs`).

![MCQ Creator Architecture](./PROJECT%2006/MCQ%20Creator%20App%20-%20Jupyter%20Notebook/mcq%20langchain.PNG)

### Project 7 — CSV Data Analysis App

- **Folder:** [`PROJECT 07/`](./PROJECT%2007/) | [Project README](./PROJECT%2007/README.md)
- **Objective:** Let users upload any CSV dataset (such as the included `employees.csv`) and ask analytical questions in plain English.
- **Problem it solves:** Enables quick exploratory data analysis without writing manual Pandas queries.
- **Main features:** CSV file uploader, natural-language query box, Pandas DataFrame agent execution, and output parsing error recovery.
- **Technologies:** Python, Streamlit, `langchain-experimental`, `langchain-google-genai`, `pandas`, `tabulate`, `python-dotenv`.
- **How it works:** Reads the uploaded CSV into a Pandas DataFrame and invokes `create_pandas_dataframe_agent` with `ChatGoogleGenerativeAI` (`gemini-3.5-flash-lite`, `temperature=0`) and `handle_parsing_errors=True`. Companion notebooks cover generic chains (`Generic+Chains+Overview.ipynb`) and utility chains (`Utility+Chains+Overview.ipynb`).
- **Setup note:** `allow_dangerous_code=True` executes LLM-generated Python code locally — only run this app with trusted CSVs and prompts. Also install `langchain-google-genai` and `pandas` if using a fresh virtual environment, as `requirements.txt` currently lists `langchain-openai`.

### Project 8 — YouTube Script Writing Tool

- **Folder:** [`PROJECT 08/`](./PROJECT%2008/) | [Project README](./PROJECT%2008/README.md)
- **Objective:** Generate a catchy YouTube video title and structured video script based on a topic, target length, creativity level, and live web search context.
- **Problem it solves:** Combines LLM creativity with up-to-date external information fetched via DuckDuckGo search.
- **Main features:** Sidebar API key input, creativity slider (`0.0` to `1.0`), target video duration input, LCEL chained generation (`prompt | llm | StrOutputParser()`), and an expandable panel displaying raw DuckDuckGo search results.
- **Technologies:** Python, Streamlit, `langchain-core`, `langchain-community`, `langchain-google-genai`, `duckduckgo-search`.

![YouTube Script Writing Tool Banner](./PROJECT%2008/Youtube%20Script%20Writing%20Tool%20-%20Source%20Code/Youtube.jpg)

### Project 9 — Website Support Chatbot

- **Folder:** [`PROJECT 09/`](./PROJECT%2009/) | [Project README](./PROJECT%2009/README.md)
- **Objective:** Crawl pages from a target website sitemap, store their chunked embeddings in Pinecone, and retrieve relevant passages and source links for user questions.
- **Problem it solves:** Provides a practical blueprint for grounding website support search on fresh site content without training a custom model.
- **Main features:** Configurable target URL and index name in `constants.py`, sitemap loading with a demo cap (`limit=5`), `RecursiveCharacterTextSplitter` (`chunk_size=1000`, `chunk_overlap=200`), 384-dim `all-MiniLM-L6-v2` Hugging Face embeddings, automatic Pinecone serverless index creation (`aws` / `us-east-1` / `cosine`), and a slider controlling the number of returned results (`1`–`5`).
- **Technologies:** Python, Streamlit, `langchain`, `langchain-community`, `langchain-huggingface`, `langchain-pinecone`, `langchain-text-splitters`, `pinecone`, `sentence-transformers`, `nest-asyncio`, `lxml`, `beautifulsoup4`.

![Support Chatbot for Website Diagram](./PROJECT%2009/Support%20Chat%20Bot%20For%20Your%20Website%20-%20%20Project%209/Support%20Chat%20Bot%20For%20Website.PNG)

### Project 10 — Automatic Ticket Classification Tool

- **Folder:** [`PROJECT 10/`](./PROJECT%2010/) | [Project README](./PROJECT%2010/README.md)
- **Objective:** Answer user support queries via policy-document RAG and classify submitted tickets into departments (**HR**, **IT**, **Transportation**).
- **Problem it solves:** Automates both self-service policy Q&A and ticket triage using a single multi-page Streamlit app.
- **Main features:** Main Q&A and ticket routing UI (`app.py`), PDF-to-Pinecone loader (`pages/Load_Data_Store.py`), SVM training/evaluation/saving tabs (`pages/Create_ML_Model.py`), and department ticket queue tabs (`pages/Pending_tickets.py`).
- **Technologies:** Python, Streamlit, LangChain, OpenAI, Pinecone, Hugging Face (`all-MiniLM-L6-v2`), scikit-learn, `joblib`, Pandas, `pypdf`.
- **How it works:** Retrieves matching chunks from the Pinecone `tickets` index to generate answers with OpenAI `load_qa_chain`, and predicts the ticket department using the saved SVM classifier (`modelsvm.pk1`, trained on `Tickets.csv`).
- **Setup note:** `requirements.txt` does not list `langchain-pinecone`; install it if running in a fresh environment.

### Project 11 — Resume Screening Assistance App

- **Folder:** [`PROJECT 11/`](./PROJECT%2011/) | [Project README](./PROJECT%2011/README.md)
- **Objective:** Rank uploaded PDF resumes against a job description and summarize the top candidates.
- **Problem it solves:** Speeds up initial resume screening by combining semantic vector similarity with concise LLM summaries.
- **Main features:** Multi-PDF upload (7 sample resumes in `Docs/`), per-session metadata isolation (`unique_id`), automatic 384-dim Pinecone serverless index creation (`proj12`), match score display, and expandable Gemini summaries.
- **Technologies:** Python, Streamlit, `langchain-core`, `langchain-google-genai`, `langchain-huggingface`, `langchain-pinecone`, `pinecone`, `pypdf`, `sentence-transformers`.
- **How it works:** Extracts text from uploaded PDFs, embeds with `all-MiniLM-L6-v2`, indexes into Pinecone, filters similarity search by `unique_id`, and summarizes each matched resume with `ChatGoogleGenerativeAI` (`gemini-3.5-flash-lite`) via LCEL (`prompt | llm | StrOutputParser()`).

### Project 12 — Email Generator App (Local LLaMA 2)

- **Folder:** [`PROJECT 12/`](./PROJECT%2012/) | [Project README](./PROJECT%2012/README.md)
- **Objective:** Draft emails locally on CPU without calling paid cloud LLM APIs.
- **Problem it solves:** Demonstrates offline/private text generation using a quantized open-source model.
- **Main features:** Topic input, sender and recipient names, and writing style selector (`Formal`, `Appreciating`, `Not Satisfied`, `Neutral`).
- **Technologies:** Python, Streamlit, `langchain-core`, `langchain-community`, `CTransformers`.
- **How it works:** Formats inputs into a `PromptTemplate` and runs inference against `TheBloke/Llama-2-7B-Chat-GGML` (`llama-2-7b-chat.ggmlv3.q8_0.bin`).
- **Setup note:** The 6.83 GB `.bin` model binary is excluded from Git via `.gitignore`; download/place it inside `Email Generator App - Source Code/` before running offline (see [Project 12 README](./PROJECT%2012/README.md)).

### Project 13 — Invoice Extraction Bot

- **Folder:** [`PROJECT 13/`](./PROJECT%2013/) | [Project README](./PROJECT%2013/README.md)
- **Objective:** Extract structured fields from multiple PDF invoices and export them as a downloadable CSV.
- **Problem it solves:** Automates manual data entry across batches of PDF invoices (3 sample PDFs in `Invoice/`).
- **Main features:** Multi-PDF upload, LLM-based structured field extraction (`Invoice no.`, `Description`, `Quantity`, `Date`, `Unit price`, `Amount`, `Total`, `Email`, `Phone number`, `Address`), DataFrame preview, and CSV download (`benchmark-tools.csv`).
- **Technologies:** Python, Streamlit, LangChain, OpenAI, `pypdf`, Pandas, Replicate (optional commented example).
- **Setup note:** `requirements.txt` does not list `pandas`; install it if running in a fresh environment.

### Project 14 — Text-to-SQL Query Helper Tool

- **Folder:** [`PROJECT 14/`](./PROJECT%2014/) | [Project README](./PROJECT%2014/README.md)
- **Objective:** Translate plain-English requests into SQL query snippets inside a Jupyter Notebook.
- **Problem it solves:** Shows how to run a compact open-source Hugging Face causal LM inside LangChain for code/query generation.
- **Main features:** Environment-based Hugging Face Hub login (`HUGGINGFACEHUB_API_TOKEN`), `transformers.pipeline` setup (`TinyLlama/TinyLlama-1.1B-Chat-v1.0`), `HuggingFacePipeline` wrapper, `PromptTemplate`, and `LLMChain`.
- **Technologies:** Python, Jupyter Notebook, LangChain, `langchain-huggingface`, `transformers`, `torch`, `accelerate`, `huggingface-hub`.

### Project 15 — Customer Care Call Summary Alert

- **Folder:** [`PROJECT 15/`](./PROJECT%2015/) | [Project README](./PROJECT%2015/README.md)
- **Objective:** Transcribe uploaded `.mp3` customer support recordings and trigger email summaries via Gmail.
- **Problem it solves:** Connects speech-to-text transcription with agentic workflow automation.
- **Main features:** Multi-file `.mp3` upload (2 sample recordings in `Call Recordings/`), Whisper `base` model transcription, and a `zero-shot-react-description` ReAct agent using `ZapierToolkit` / `ZapierNLAWrapper`.
- **Technologies:** Python, Streamlit, LangChain, `openai-whisper`, `ffmpeg-python`, OpenAI, Zapier NLA, `python-dotenv`.
- **Setup note:** Install `python-dotenv` alongside `requirements.txt` and ensure `ffmpeg` is available on your system for Whisper.

### Project 16 — Code Review Analyst App

- **Folder:** [`PROJECT 16/`](./PROJECT%2016/) | [Project README](./PROJECT%2016/README.md)
- **Objective:** Upload a Python `.py` file and receive line-by-line review suggestions as Markdown and a downloadable `.txt` report.
- **Problem it solves:** Demonstrates using chat message roles (`SystemMessage` / `HumanMessage`) for automated developer code reviews.
- **Main features:** `.py` file uploader (sample `code.py` included), Gemini review generation (`gemini-3.5-flash-lite`, `temperature=0.3`), Markdown output, and timestamped `.txt` download link.
- **Technologies:** Python, Streamlit, `langchain-core`, `langchain-google-genai`, `python-dotenv`.

---

## Learning Outcomes

Across these **16 projects** and companion notebooks, this repository demonstrates practical hands-on experience with:

- Integrating multiple LLM providers (Google Gemini, OpenAI, Hugging Face) and local quantized models (`CTransformers`) behind a consistent LangChain interface.
- Designing effective system prompts, parameterized templates, and few-shot dynamic example selection.
- Managing stateful chat history and summarization-based memory in Streamlit applications.
- Implementing document ingestion pipelines for CSV, PDF, text, audio (`.mp3`), and XML sitemap sources.
- Building semantic search, metadata-filtered retrieval, and hybrid ML + RAG workflows using FAISS, Chroma, Pinecone, and scikit-learn.
- Using LCEL pipelines, output parsers, DataFrame agents, external search tools, Whisper transcription, and Zapier NLA ReAct agents in end-to-end prototypes.
- Handling secrets securely with environment variables, `.env.example` templates, and `.gitignore` hygiene.

---

## Future Improvements

Possible enhancements for future iterations:

- Standardize `requirements.txt` across all projects (adding `langchain-google-genai` and `pandas` where `app.py` uses them, and pinning tested package versions).
- Upgrade Project 3's deprecated `CSVLoader` import path to `langchain_community.document_loaders.CSVLoader` and pass `key="input"` instead of the built-in `input` function.
- Wire the `numberOfWords` slider in Project 4 into the prompt template so the requested limit is explicitly sent to the model.
- Add robust error handling, empty-input checks, and loading spinners across Projects 3, 4, 5, 7, 8, and 9.
- Extend Project 9 from semantic chunk retrieval into a full RAG answer-generation chatbot with source citations.
- Add unit tests (mocking LLM/vector store calls) and a unified CI workflow for linting and syntax checks.
- Deploy selected Streamlit apps to Streamlit Community Cloud or Hugging Face Spaces.

---

## Security Guidelines

- **Never commit `.env` files** or plain credential files (such as `env`) to version control.
- **Never hardcode API keys** in `.py` files, notebooks (`.ipynb`), constants files, or comments.
- **Always load secrets from environment variables** (`os.getenv(...)` with `python-dotenv`) or secure password inputs at runtime.
- **Rotate any exposed credentials immediately** if a key is ever pasted into source code, sample configs, or notebooks.
- **Keep dependencies documented** in each project's `requirements.txt` and review packages that execute generated code (such as `allow_dangerous_code=True` in Project 7).

---

## Author and Acknowledgements

- **Author:** *Mayank kalode*
- **GitHub:** *https://github.com/mayankkalode275*
- **LinkedIn:** *https://www.linkedin.com/in/mayank-kalode-3aa324291/*

