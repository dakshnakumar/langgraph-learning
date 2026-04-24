import json
from typing import List , Dict, Any
from langchain_core.messages import AIMessage, BaseMessage, ToolMessage, HumanMessage
from langchain_community.tools import TavilySearchResults
from dotenv import load_dotenv

load_dotenv()


tavily_tool = TavilySearchResults(max_results=5)

def execute_tools(state: List[BaseMessage]) -> List[BaseMessage]:
    last_ai_message: AIMessage = state[-1]

    if not hasattr(last_ai_message, "tool_calls") or not last_ai_message.tool_calls:
        return []
    
    #Process the AnswerQuestion or ReviseAnswer tool calls to extract search queries
    tool_message = []

    for tool_call in last_ai_message.tool_calls:
        if tool_call["name"] in ["AnswerQuestion", "ReviseAnswer"]:
            call_id = tool_call["id"]
            search_quries = tool_call["args"].get("search_queries", [])
            
            #Execute each search query using tavily tool
            query_results = {}
            for query in search_quries:
                result = tavily_tool.invoke(query)
                query_results[query] = result


            #create a tool message with the results
            tool_message.append(
                ToolMessage(
                    tool_call_id=call_id,
                    content=json.dumps(query_results)
                    )
            )

    return tool_message







