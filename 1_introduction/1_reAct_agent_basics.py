from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.tools import TavilySearchResults
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv

load_dotenv()

# Initialize the LLM
llm = ChatGoogleGenerativeAI(model="gemini-2.5-pro")


search_tool = TavilySearchResults(search_depth="basic")

tools = [search_tool]

# 1. Create the agent using LangGraph's prebuilt function
agent = create_react_agent(llm, tools)

result = agent.invoke (
    {"messages": [("user", "give me funny tweet about current politics of Tamilnadu")]}
)
print(result["messages"][-1].content)
  