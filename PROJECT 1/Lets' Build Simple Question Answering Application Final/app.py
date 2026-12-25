
import streamlit as st
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables from .env
load_dotenv()

# Streamlit page configuration
st.set_page_config(
    page_title="LangChain Question Answering App",
    page_icon="🤖",
    layout="centered"
)

# Initialize Gemini model
@st.cache_resource
def initialize_llm():

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is missing. Check your .env file.")

    return ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=api_key
    )

# Function to generate answer
def load_answer(question):

    llm = initialize_llm()

    response = llm.invoke(question)

    return response.content


# Application UI
st.title("🤖 LangChain Question Answering App")

st.write(
    "Ask any question and get an AI-generated answer using Google Gemini."
)

st.divider()

# User input
user_input = st.text_input(
    "Enter your question:",
    placeholder="Example: What is Artificial Intelligence?"
)

# Generate answer
if st.button("Generate Answer", type="primary"):

    if user_input.strip():

        with st.spinner("Generating your answer..."):

            try:
                answer = load_answer(user_input)

                st.subheader("Answer")
                st.success("Answer generated successfully!")
                st.write(answer)

            except Exception as e:
                st.error("Unable to generate an answer.")
                st.exception(e)

    else:
        st.warning("Please enter a question first.")

st.divider()

st.caption("Powered by Streamlit, LangChain and Google Gemini")
