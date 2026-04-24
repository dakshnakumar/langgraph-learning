from typing import List, Sequence
from dotenv import load_dotenv
from langchain_core.messages import BaseMessage, HumanMessage
from langgraph.graph import END, MessageGraph
from chains import  generation_chain , reflection_chain

load_dotenv()

graph = MessageGraph()
REFLECT = "reflect"
GENERATE = "generate"

def generate_node(state):
    return generation_chain.invoke({
        "messages": state})

def reflect_node(state):
    return reflection_chain.invoke({
        "messages": state})

graph.add_node(GENERATE, generate_node)
graph.add_node(REFLECT, reflect_node)

graph.set_entry_point(GENERATE)
 
def should_continue(state):
   # The state grows by 2 messages per full GENERATE -> REFLECT -> GENERATE cycle.
   # Initial state (1 message) + 1st GENERATE (1 message) = 2 messages.
   # 1st REFLECT (1 message) + 2nd GENERATE (1 message) = 2 more messages (total 4).
   if(len(state) > 4): # This allows for one full reflection cycle (2 generations) before ending.
       return END
   return REFLECT

graph.add_conditional_edges(
    GENERATE,
    should_continue,
    {
        REFLECT: REFLECT, # If should_continue returns REFLECT, go to REFLECT
        END: END          # If should_continue returns END, go to END
    })
graph.add_edge(REFLECT, GENERATE)

app = graph.compile()

print(app.get_graph().draw_mermaid())
app.get_graph().print_ascii()

response = app.invoke(HumanMessage(content="AI agents taking over content creation"))

print(response)