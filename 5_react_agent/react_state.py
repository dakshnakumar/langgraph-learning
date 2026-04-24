import operator
from typing import Annotated, TypedDict , Union

from langchain_core.agents import  AgentAction, AgentFinish

class AgentState(TypedDict):
    input: str
    agent_outcome: Union[AgentAction, AgentFinish,None]

    #Here Tuple is used because it holds a fixed number of heterogeneous item(an Action object and string)
    # List is used because it holds a variable number of homogeneous items (multiple "Step" tuples in chronological order) 
    intermediate_steps: Annotated[list[tuple[AgentAction,str]], operator.add]