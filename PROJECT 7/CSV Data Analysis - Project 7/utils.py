from langchain_experimental.agents import create_pandas_dataframe_agent
from langchain_google_genai import ChatGoogleGenerativeAI
import pandas as pd


def query_agent(data, query):
    # Parse the CSV file and create a Pandas DataFrame from its contents
    df = pd.read_csv(data)

    # Initialize Gemini
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        temperature=0,
    )

    # Create a Pandas DataFrame agent with parsing-error handling
    agent = create_pandas_dataframe_agent(
        llm,
        df,
        verbose=True,
        allow_dangerous_code=True,
        agent_executor_kwargs={"handle_parsing_errors": True},
    )

    response = agent.invoke(query)
    return response["output"]