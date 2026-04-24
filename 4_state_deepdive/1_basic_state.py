from typing import TypedDict
from langgraph.graph import END, StateGraph

class SimpleState(TypedDict):
    count:int


graph = StateGraph(SimpleState)

def increment(state: SimpleState):
    state['count'] +=1
    return state

def should_continue(state:SimpleState):
    if state['count'] == 5:
        return "end"
    return "continue"

graph.add_node("increment",increment)

graph.set_entry_point("increment")

graph.add_conditional_edges(
    "increment",
    should_continue,
    {
        "continue": "increment",
         "end":END
    }
)



app = graph.compile()

state = {"count":0}

result = app.invoke(state)
print(result)