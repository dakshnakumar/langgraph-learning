from typing import List

from langchain_core.messages import BaseMessage, ToolMessage
from langgraph.graph import END, MessageGraph
from dotenv import load_dotenv

from chains import first_responder_chain, revisor_chain
from execute_tools import execute_tools

load_dotenv() # Load environment variables from .env file

graph = MessageGraph()

MAX_ITERATIONS = 2

graph.add_node("Responder_node",first_responder_chain)
graph.add_node("Tools",execute_tools)
graph.add_node("Revisor_node",revisor_chain)

graph.add_edge("Responder_node","Tools")
graph.add_edge("Tools","Revisor_node")

def event_loop(state: List[BaseMessage]) -> str:

    count_tool_visits = sum(isinstance(item, ToolMessage) for item in state)
    num_iterations = count_tool_visits
    if num_iterations > MAX_ITERATIONS:
        return END
    return "Tools"

graph.add_conditional_edges("Revisor_node",event_loop,{
    "Tools": "Tools",
    END: END
})

graph.set_entry_point("Responder_node")

app = graph.compile()

print(app.get_graph().draw_mermaid())
app.get_graph().print_ascii()


response = app.invoke(
    "Suggest some ideas for startups to create an tool for productivity which can be use agents in the backend"
)

print(response[-1].tool_calls[0]["args"]["answer"])
