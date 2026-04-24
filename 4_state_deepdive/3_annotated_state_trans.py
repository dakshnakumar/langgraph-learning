from typing import TypedDict,List,Annotated
from langgraph.graph import END, StateGraph
import operator

class SimpleState(TypedDict):
    count:int
    sum:Annotated[int,operator.add]
    history:Annotated[List[int],operator.concat]




graph = StateGraph(SimpleState)

def increment(state: SimpleState):
    new_count = state["count"] + 1
    return {
        "count":new_count,
        "sum":  new_count,
        "history":[new_count]

    }

def should_continue(state:SimpleState):
    if state['count'] < 5:
        return "continue"
    return "end"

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

state = {"count":0,"sum":0,"history":[]}

result = app.invoke(state)
print(result)