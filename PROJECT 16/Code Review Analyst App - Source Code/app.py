import base64
from io import StringIO
import os
import time
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st

# Load environment variables from a .env file into the application's environment
load_dotenv(override=True)

st.title("Let's do code review for your python code")
st.header("Please upload your .py file here:")


# Function to download text content as a file using Streamlit
def text_downloader(raw_text):
  # Generate a timestamp for the filename to ensure uniqueness
  timestr = time.strftime("%Y%m%d-%H%M%S")

  # Encode the raw text in base64 format for file download
  b64 = base64.b64encode(raw_text.encode()).decode()

  # Create a new filename with a timestamp
  new_filename = f"code_review_analysis_file_{timestr}_.txt"

  st.markdown("#### Download File ✅")

  # Create an HTML link with the encoded content and filename for download
  href = (
      f'<a href="data:file/txt;base64,{b64}" download="{new_filename}">Click'
      " Here!!</a>"
  )

  # Display the HTML link using Streamlit markdown
  st.markdown(href, unsafe_allow_html=True)


# Capture the .py file data
data = st.file_uploader("Upload python file", type=".py")

if data:
  api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
  if not api_key:
    st.error("Missing GOOGLE_API_KEY (or GEMINI_API_KEY) in your .env file.")
    st.stop()

  # Create a StringIO object and initialize it with the decoded content of 'data'
  stringio = StringIO(data.getvalue().decode("utf-8"))

  # Read the content of the StringIO object
  fetched_data = stringio.read()

  # Initialize ChatGoogleGenerativeAI with Gemini
  chat = ChatGoogleGenerativeAI(
      model="gemini-3.5-flash-lite",
      google_api_key=api_key,
      temperature=0.3,
  )

  # Create a SystemMessage providing the assistant's role
  systemMessage = SystemMessage(
      content=(
          "You are a code review assistant. Provide detailed suggestions to"
          " improve the given Python code along by mentioning the existing"
          " code line by line with proper indent."
      )
  )

  # Create a HumanMessage with the uploaded Python code
  humanMessage = HumanMessage(content=fetched_data)

  # Call Gemini with the list of messages
  with st.spinner("Reviewing your code..."):
    finalResponse = chat.invoke([systemMessage, humanMessage])

  # Extract clean text from Gemini's response (handles both str and list of content blocks)
  content = finalResponse.content
  if isinstance(content, list):
    review_text = "".join(
        block["text"]
        if isinstance(block, dict) and "text" in block
        else str(block)
        for block in content
    )
  else:
    review_text = str(content)

  # Display review comments
  st.markdown(review_text)

  # Download review comments file
  text_downloader(review_text)