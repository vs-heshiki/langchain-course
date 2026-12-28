from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langchain.tools import tool
from langchain_openai import ChatOpenAI
from tavily import TavilyClient

load_dotenv()

tavily_client = TavilyClient()

@tool
def search(query: str) -> str:
    """
    Tool that searchs over internet

    Args:
        query (str): The query to serch for

    Returns:
        The search result
    """
    print(f"Searching for {query}")
    return tavily_client.search(query=query) # type: ignore


llm = ChatOpenAI(model="gpt-6-luna")
tools = [search]
agent = create_agent(model=llm, tools=tools)


def main():
    print("Hello from langchain-course!")
    result = agent.invoke(
        {"messages": [HumanMessage(content="What is the weather in Tokyo")]}
    )
    print(result)

if __name__ == "__main__":
    main()
 