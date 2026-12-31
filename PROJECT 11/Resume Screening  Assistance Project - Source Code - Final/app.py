import os
import uuid
from dotenv import load_dotenv
import streamlit as st
from utils import *

# Creating session variables
if "unique_id" not in st.session_state:
  st.session_state["unique_id"] = ""


def main():
  load_dotenv()

  st.set_page_config(page_title="Resume Screening Assistance")
  st.title("HR - Resume Screening Assistance...💁 ")
  st.subheader("I can help you in resume screening process")

  job_description = st.text_area(
      "Please paste the 'JOB DESCRIPTION' here...", key="1"
  )
  document_count = st.text_input("No. of 'RESUMES' to return", key="2")
  # Upload the Resumes (pdf files)
  pdf = st.file_uploader(
      "Upload resumes here, only PDF files allowed",
      type=["pdf"],
      accept_multiple_files=True,
  )

  submit = st.button("Help me with the analysis")

  if submit:
    pinecone_api_key = os.getenv("PINECONE_API_KEY")
    gemini_api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")

    if not pinecone_api_key:
      st.error("Missing PINECONE_API_KEY in your .env file.")
      return
    if not gemini_api_key:
      st.error("Missing GOOGLE_API_KEY (or GEMINI_API_KEY) in your .env file.")
      return
    if not pdf:
      st.warning("Please upload at least one PDF resume.")
      return

    with st.spinner("Wait for it..."):
      # Creating a unique ID so we only query the current user's uploaded resumes
      st.session_state["unique_id"] = uuid.uuid4().hex

      # Create a documents list out of all uploaded PDF files
      final_docs_list = create_docs(pdf, st.session_state["unique_id"])

      # Displaying the count of resumes uploaded
      st.write("*Resumes uploaded*: " + str(len(final_docs_list)))

      # Create embeddings instance
      embeddings = create_embeddings_load_data()

      # Push data to Pinecone
      push_to_pinecone(
          pinecone_api_key,
          "us-east-1",
          "proj12",
          embeddings,
          final_docs_list,
      )

      # Fetch relevant documents from Pinecone
      k = (
          int(document_count)
          if document_count.strip().isdigit() and int(document_count) > 0
          else 2
      )
      relevant_docs = similar_docs(
          job_description,
          k,
          pinecone_api_key,
          "us-east-1",
          "proj12",
          embeddings,
          st.session_state["unique_id"],
      )

      # Introducing a line separator
      st.write(":heavy_minus_sign:" * 30)

      # Display each matched resume on the UI
      for item, (doc, score) in enumerate(relevant_docs, start=1):
        st.subheader("👉 " + str(item))

        # Displaying filename
        st.write("**File**: " + doc.metadata.get("name", "Unknown"))

        # Expander for Match Score & Gemini Summary
        with st.expander("Show me 👀"):
          st.info("**Match Score**: " + str(score))

          summary = get_summary(doc)
          st.write("**Summary**: " + summary)

    st.success("Hope I was able to save your time❤️")


# Invoking main function
if __name__ == "__main__":
  main()