import streamlit as st
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import (
    AIMessage,
    HumanMessage,
    SystemMessage
)

# ----------------------------------
# Load environment variables
# ----------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOT_ENV_PATH = os.path.join(BASE_DIR, ".env")
PLAIN_ENV_PATH = os.path.join(BASE_DIR, "env")

if os.path.exists(DOT_ENV_PATH):
    load_dotenv(dotenv_path=DOT_ENV_PATH, override=True)
elif os.path.exists(PLAIN_ENV_PATH):
    load_dotenv(dotenv_path=PLAIN_ENV_PATH, override=True)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# ----------------------------------
# Streamlit page configuration
# ----------------------------------
st.set_page_config(
    page_title="Gemini Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Gemini Chatbot")
st.caption("Chat with an AI assistant powered by LangChain and Google Gemini.")

# ----------------------------------
# Initialize Gemini model
# ----------------------------------
@st.cache_resource
def initialize_llm(api_key):
    return ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=api_key,
        temperature=0
    )

# ----------------------------------
# Helper to clean Gemini response
# ----------------------------------
def extract_text(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "".join(
            block.get("text", "") if isinstance(block, dict) else str(block)
            for block in content
        )
    return str(content)

# ----------------------------------
# System message & chat history
# ----------------------------------
SYSTEM_MESSAGE = SystemMessage(
    content=(
        "You are a helpful AI assistant. "
        "Answer questions clearly and directly in simple English. "
        "Avoid unnecessary headings, signatures, greetings, and extra information. "
        "Remember the previous conversation."
    )
)

if "sessionMessages" not in st.session_state:
    st.session_state.sessionMessages = [SYSTEM_MESSAGE]

# ----------------------------------
# Function to generate response
# ----------------------------------
def load_answer(question):
    chat = initialize_llm(GEMINI_API_KEY)
    st.session_state.sessionMessages.append(HumanMessage(content=question))

    try:
        assistant_answer = chat.invoke(st.session_state.sessionMessages)
        clean_reply = extract_text(assistant_answer.content)
        st.session_state.sessionMessages.append(AIMessage(content=clean_reply))
        return clean_reply
    except Exception:
        st.session_state.sessionMessages.pop()
        raise

# ----------------------------------
# Display previous conversation
# ----------------------------------
for message in st.session_state.sessionMessages:
    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.markdown(message.content)
    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(message.content)

# ----------------------------------
# User input & response generation
# ----------------------------------
user_input = st.chat_input("Type your message here...")

if user_input:
    if not GEMINI_API_KEY:
        st.error("Gemini API key not found. Please check your .env file.")
        st.caption(f"Expected file location: {DOT_ENV_PATH}")
    else:
        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    response = load_answer(user_input)
                    st.markdown(response)
                except Exception as e:
                    st.error("Unable to generate a response.")
                    st.exception(e)

# ----------------------------------
# Sidebar
# ----------------------------------
st.sidebar.title("Chat Settings")

if st.sidebar.button("Clear Chat", use_container_width=True):
    st.session_state.sessionMessages = [SYSTEM_MESSAGE]
    st.rerun()

st.sidebar.caption("Powered by Streamlit, LangChain and Google Gemini.")