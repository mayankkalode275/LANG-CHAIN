import asyncio
import os
from langchain_community.document_loaders.sitemap import SitemapLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_pinecone import PineconeVectorStore
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pinecone import Pinecone, ServerlessSpec


# Function to fetch data from website
# here we are passing a limit value of 5 so that we dont end up getting every link as its just a demo project
def get_website_data(sitemap_url, limit=5):
  loop = asyncio.new_event_loop()
  asyncio.set_event_loop(loop)
  loader = SitemapLoader(sitemap_url)

  docs = loader.load()
  return docs[:limit]


# Function to split data into smaller chunks
def split_data(docs):
  text_splitter = RecursiveCharacterTextSplitter(
      chunk_size=1000,
      chunk_overlap=200,
      length_function=len,
  )

  docs_chunks = text_splitter.split_documents(docs)
  return docs_chunks


# Function to create embeddings instance
def create_embeddings():
  embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
  return embeddings


# Function to push data to Pinecone
def push_to_pinecone(pinecone_apikey, pinecone_index_name, embeddings, docs):
  os.environ["PINECONE_API_KEY"] = pinecone_apikey
  pc = Pinecone(api_key=pinecone_apikey)

  # Auto-create a classic dense vector index (384 dims for all-MiniLM-L6-v2) if it doesn't exist
  if not pc.has_index(pinecone_index_name):
    pc.create_index(
        name=pinecone_index_name,
        dimension=384,
        metric="cosine",
        spec=ServerlessSpec(cloud="aws", region="us-east-1"),
    )

  index = PineconeVectorStore.from_documents(
      docs, embeddings, index_name=pinecone_index_name
  )
  return index


# Function to pull index data from Pinecone
def pull_from_pinecone(pinecone_apikey, pinecone_index_name, embeddings):
  os.environ["PINECONE_API_KEY"] = pinecone_apikey
  Pinecone(api_key=pinecone_apikey)

  index = PineconeVectorStore.from_existing_index(
      index_name=pinecone_index_name, embedding=embeddings
  )
  return index


# This function will help us in fetching the top relevant documents from our vector store - Pinecone Index
def get_similar_docs(index, query, k=2):
  similar_docs = index.similarity_search(query, k=k)
  return similar_docs