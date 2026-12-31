import os
import time
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_pinecone import PineconeVectorStore
from pinecone import Pinecone, ServerlessSpec
from pinecone.exceptions import PineconeApiException
from pypdf import PdfReader


# Extract text from PDF file
def get_pdf_text(pdf_doc):
  text = ""
  pdf_reader = PdfReader(pdf_doc)
  for page in pdf_reader.pages:
    text += page.extract_text() or ""
  return text


# Iterate over uploaded PDF files one by one
def create_docs(user_pdf_list, unique_id):
  docs = []
  for filename in user_pdf_list:
    chunks = get_pdf_text(filename)

    # Adding data & metadata to our list
    docs.append(
        Document(
            page_content=chunks,
            metadata={
                "name": filename.name,
                "id": filename.file_id,
                "type": filename.type,
                "size": filename.size,
                "unique_id": unique_id,
            },
        )
    )
  return docs


# Create embeddings instance (384 dimensions)
def create_embeddings_load_data():
  embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
  return embeddings


# Push data to Pinecone
def push_to_pinecone(
    pinecone_apikey, pinecone_environment, pinecone_index_name, embeddings, docs
):
  os.environ["PINECONE_API_KEY"] = pinecone_apikey
  pc = Pinecone(api_key=pinecone_apikey)

  # Auto-create a classic schemaless dense vector index (384 dims for all-MiniLM-L6-v2)
  if not pc.has_index(pinecone_index_name):
    try:
      pc.create_index(
          name=pinecone_index_name,
          dimension=384,
          metric="cosine",
          spec=ServerlessSpec(cloud="aws", region="us-east-1"),
      )
    except PineconeApiException as e:
      if e.status != 409:  # Ignore "ALREADY_EXISTS"
        raise

  PineconeVectorStore.from_documents(
      docs, embeddings, index_name=pinecone_index_name
  )


# Pull index from Pinecone
def pull_from_pinecone(
    pinecone_apikey, pinecone_environment, pinecone_index_name, embeddings
):
  # Optional delay for free-tier index indexing propagation
  print("10secs delay...")
  time.sleep(10)

  os.environ["PINECONE_API_KEY"] = pinecone_apikey
  Pinecone(api_key=pinecone_apikey)

  index = PineconeVectorStore.from_existing_index(
      index_name=pinecone_index_name, embedding=embeddings
  )
  return index


# Fetch relevant resumes from Pinecone based on job description & unique_id
def similar_docs(
    query,
    k,
    pinecone_apikey,
    pinecone_environment,
    pinecone_index_name,
    embeddings,
    unique_id,
):
  index = pull_from_pinecone(
      pinecone_apikey, pinecone_environment, pinecone_index_name, embeddings
  )
  results = index.similarity_search_with_score(
      query, int(k), filter={"unique_id": unique_id}
  )
  return results


# Summarize a resume document using Gemini
def get_summary(current_doc):
  api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
  llm = ChatGoogleGenerativeAI(
      model="gemini-3.5-flash-lite",
      google_api_key=api_key,
      temperature=0,
  )

  prompt = PromptTemplate(
      input_variables=["text"],
      template=(
          "Summarize the following resume concisely, highlighting key skills,"
          " experience, and qualifications:\n\n{text}"
      ),
  )

  chain = prompt | llm | StrOutputParser()
  summary = chain.invoke({"text": current_doc.page_content})
  return summary