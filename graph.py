# from langgraph.graph import END
#
# from langgraph.graph import StateGraph
# from typing_extensions import TypedDict
#
# from agents import router_agent, news_agent
# from guardrail import input_guardrail_node
#
#
# class AgentState(TypedDict):
#     input: str
#     route : str
#     response: str
#     blocked: bool
#     reason: str
#
# def input_decision(state):
#     if state.get("blocked"):
#         return "end"
#     return "router"
#
#
# graph = StateGraph(AgentState)
#
# graph.add_node("input_guard" , input_guardrail_node)
# graph.add_node ("router" , router_agent)
# graph.add_node ("news" , news_agent)
#
# graph.set_entry_point("input_guard")
#
# graph.add_conditional_edges("input_guard" , input_decision,
#                                  {"router" : "router",
#                                   "end" : END })
#
# def router_decision(state):
#     if state["route"] == "news":
#         return "news"
#     else:
#         return "news"
#
# graph.add_conditional_edges("router" , router_decision,
#                             {"news" : "news_agent"})
# graph.add_edge("news_agent" , END )
#
# compiled_graph = graph.compile()








# from langgraph.graph import StateGraph, END # Use LangGraph END
# from typing_extensions import TypedDict
#
# from agents import router_agent, news_agent, scam_agent
# from guardrail import input_guardrail_node
#
# class AgentState(TypedDict):
#     input: str
#     route : str
#     response: str
#     blocked: bool
#     reason: str
#
# def input_decision(state):
#     if state.get("blocked"):
#         return "end"
#     return "router"
#
# graph = StateGraph(AgentState)
#
# # 1. Define nodes with specific keys
# graph.add_node("input_guard", input_guardrail_node)
# graph.add_node("router", router_agent)
# graph.add_node("news", news_agent) # The key here is "news"
# graph.add_node("scam_agent", scam_agent)
#
# graph.set_entry_point("input_guard")
#
# graph.add_conditional_edges(
#     "input_guard",
#     input_decision,
#     {
#         "router": "router",
#         "end": END
#     }
# )
#
# def router_decision(state):
#     if state["route"] == "news":
#         return "news"
#     elif state["route"] == "scam":
#         return "scam"
#     else:
#         return "news"
#
#
# # 2. Match the key "news" here
# graph.add_conditional_edges(
#     "router",
#     router_decision,
#     {"news": "news"}
# )
# graph.add_edge("news_agent" , END)
# graph.add_edge("scam_agent" , END)
#
# # 3. Match the key "news" here as the starting point
# graph.add_edge("news", END)
#
# compiled_graph = graph.compile()




from langgraph.graph import StateGraph, END
from typing_extensions import TypedDict

from agents import router_agent, news_agent, scam_agent
from guardrail import input_guardrail_node

class AgentState(TypedDict):
    input: str
    route : str
    response: str
    blocked: bool
    reason: str

def input_decision(state):
    if state.get("blocked"):
        return "end"
    return "router"

graph = StateGraph(AgentState)

# 1. Define nodes - Me names thama edges walatath danna ona
graph.add_node("input_guard", input_guardrail_node)
graph.add_node("router", router_agent)
graph.add_node("news", news_agent)
graph.add_node("scam", scam_agent) # Nama "scam" kiyala damma

graph.set_entry_point("input_guard")

graph.add_conditional_edges(
    "input_guard",
    input_decision,
    {
        "router": "router",
        "end": END
    }
)

def router_decision(state):
    if state["route"] == "news":
        return "news"
    if state["route"] == "scam":
        return "scam"
    else:
        return "news"

# 2. Node names exact match wenna ona
graph.add_conditional_edges(
    "router",
    router_decision,
    {
        "news": "news",
        "scam": "scam"
    }
)

# 3. Edges iwara karanna (Parana "news_agent" danna epa)
graph.add_edge("news", END)
graph.add_edge("scam", END)

compiled_graph = graph.compile()
