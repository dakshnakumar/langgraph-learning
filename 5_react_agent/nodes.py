from dotenv import load_dotenv
from langgraph.prebuilt import ToolNode
from agent_reason_runnable import react_agent_runnable, tools
from react_state import AgentState
from langchain_core.agents import AgentAction


load_dotenv()

def reason_node(state: AgentState):
    try:
        agent_outcome = react_agent_runnable.invoke(state)
    except Exception as e:
        # Handle OutputParserException (e.g. when LLM returns an empty string)
        agent_outcome = AgentAction(
            tool="_Exception",
            tool_input="Invalid or empty response format",
            log=f"Parsing Error: {str(e)}\nPlease make sure to respond strictly using the 'Action: tool_name' and 'Action Input: input' format, or use 'Final Answer:' if you have the answer."
        )
    return {"agent_outcome": agent_outcome}


# tool_executor = ToolNode(tools)

def act_node(state: AgentState):
    agent_action = state["agent_outcome"]
    
    # Extract tool name and input from AgentAction

    tool_name = agent_action.tool
    tool_input = agent_action.tool_input

    tool_function = None
    for tool in tools:
        if tool.name == tool_name:
            tool_function = tool
            break

    if tool_function:
        if isinstance(tool_input,dict):
            output = tool_function.invoke(**tool_input)
        else:
            output = tool_function.invoke(tool_input)
    else:
        output = f"Tool '{tool_name}' not found"

    return {"intermediate_steps":[(agent_action,str(output))]}