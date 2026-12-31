from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI


# Function to generate video script
def generate_script(prompt, video_length, creativity, api_key):

  # Template for generating 'Title'
  title_template = PromptTemplate(
      input_variables=['subject'],
      template=(
          'Please come up with a title for a YouTube video on the {subject}.'
      ),
  )

  # Template for generating 'Video Script' using search engine
  script_template = PromptTemplate(
      input_variables=['title', 'DuckDuckGo_Search', 'duration'],
      template=(
          'Create a script for a YouTube video based on this title for me.'
          ' TITLE: {title} of duration: {duration} minutes using this search'
          ' data {DuckDuckGo_Search}'
      ),
  )

  # Setting up Gemini LLM (using the API key from the Streamlit sidebar)
  llm = ChatGoogleGenerativeAI(
      temperature=creativity,
      google_api_key=api_key,
      model='gemini-3.5-flash-lite',
  )

  # Creating chains using modern LCEL pipe syntax (replaces LLMChain)
  parser = StrOutputParser()
  title_chain = title_template | llm | parser
  script_chain = script_template | llm | parser

  # DuckDuckGo Search tool
  search = DuckDuckGoSearchRun()

  # Executing the chain for 'Title'
  title = title_chain.invoke({'subject': prompt})

  # Executing DuckDuckGo search and the chain for 'Video Script'
  search_result = search.invoke(prompt)
  script = script_chain.invoke({
      'title': title,
      'DuckDuckGo_Search': search_result,
      'duration': video_length,
  })

  # Returning the output
  return search_result, title, script