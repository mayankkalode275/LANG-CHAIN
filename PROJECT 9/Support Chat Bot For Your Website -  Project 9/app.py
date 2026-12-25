import os
import constants
import streamlit as st
from utils import *

# Creating Session State Variables
if 'HuggingFace_API_Key' not in st.session_state:
  st.session_state['HuggingFace_API_Key'] = ''
if 'Pinecone_API_Key' not in st.session_state:
  st.session_state['Pinecone_API_Key'] = ''

st.title('🤖 AI Assistance For Website')

# ******** SIDEBAR Functionality ********
st.sidebar.title('😎🗝️')
st.session_state['HuggingFace_API_Key'] = st.sidebar.text_input(
    "What's your HuggingFace API key?", type='password'
)
st.session_state['Pinecone_API_Key'] = st.sidebar.text_input(
    "What's your Pinecone API key?", type='password'
)

# Set environment variables for Pinecone and HuggingFace
os.environ['PINECONE_API_KEY'] = st.session_state['Pinecone_API_Key']
os.environ['HUGGINGFACEHUB_API_TOKEN'] = st.session_state['HuggingFace_API_Key']

load_button = st.sidebar.button('Load data to Pinecone', key='load_button')

if load_button:
  if (
      st.session_state['HuggingFace_API_Key'] != ''
      and st.session_state['Pinecone_API_Key'] != ''
  ):
    site_data = get_website_data(constants.WEBSITE_URL)
    st.write('Data pull done...')

    chunks_data = split_data(site_data)
    st.write('Splitting data done...')

    embeddings = create_embeddings()
    st.write('Embeddings instance creation done...')

    push_to_pinecone(
        st.session_state['Pinecone_API_Key'],
        constants.PINECONE_INDEX,
        embeddings,
        chunks_data,
    )
    st.write('Pushing data to Pinecone done...')

    st.sidebar.success('Data pushed to Pinecone successfully!')
  else:
    st.sidebar.error('Ooopssss!!! Please provide API keys.....')

# ******** Main Page Functionality ********
prompt = st.text_input('How can I help you my friend ❓', key='prompt')
document_count = st.slider(
    'No. of links to return 🔗 - (1 LOW || 5 HIGH)', 1, 5, 2, step=1
)

submit = st.button('Search')

if submit:
  if (
      st.session_state['HuggingFace_API_Key'] != ''
      and st.session_state['Pinecone_API_Key'] != ''
  ):
    embeddings = create_embeddings()
    st.write('Embeddings instance creation done...')

    index = pull_from_pinecone(
        st.session_state['Pinecone_API_Key'],
        constants.PINECONE_INDEX,
        embeddings,
    )
    st.write('Pinecone index retrieval done...')

    relevant_docs = get_similar_docs(index, prompt, document_count)

    st.success('Please find the search results:')
    for i, document in enumerate(relevant_docs, start=1):
      st.write(f'👉 **Result : {i}**')
      st.write('**Info**: ' + document.page_content)
      st.write('**Link**: ' + document.metadata.get('source', 'N/A'))
  else:
    st.sidebar.error('Ooopssss!!! Please provide API keys.....')