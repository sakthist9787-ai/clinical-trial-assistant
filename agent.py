from langchain_core.messages import AIMessage, SystemMessage
from langchain_core.tools import tool
from langchain_ollama import ChatOllama
from langgraph.graph import END, START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode

from assistant import answer

def show(question):
    # Return the exact protocol text, never a rewritten version
    status, result, score = answer(question)
    if not result:
        return f"Status: {status}"
    lines = [f"Status: {status}", result["text"]]
    if "rule" in result:
        lines.append("Rule: " + result["rule"])
    lines.append(f"Source: {result['source']} - {result['heading']}")
    return "\n".join(lines)

@tool
def check_visit_window(study: str, visit: int, day: int) -> str:
    """Check if a visit happened on an allowed day.
    Use only when the question gives a study, a visit number and the actual day."""
    return show(f"{study} Visit {visit} on Day {day}")

@tool
def search_protocol(question: str) -> str:
    """Find a rule in a study protocol: who can join, who cannot join,
    planned visit days, or how to report deviations. Pass the full question."""
    return show(question)

TOOLS = [check_visit_window, search_protocol]

RULES = SystemMessage(
    "You help clinical trial staff with study protocols. "
    "If the question says a visit happened on a certain day, use check_visit_window. "
    "For any other question about a study, use search_protocol and copy the "
    "user's full question, including the study code. "
    "If the question is not about a study, do not call a tool."
)

model = ChatOllama(model="llama3.2", temperature=0).bind_tools(TOOLS)

def choose_tool(state: MessagesState):
    return {"messages": [model.invoke([RULES] + state["messages"])]}

def refuse(state: MessagesState):
    # No tool was chosen, so ignore whatever the model wrote
    return {"messages": [AIMessage("I can only answer questions about the study protocols.")]}

def route(state: MessagesState):
    return "tools" if state["messages"][-1].tool_calls else "refuse"

def after_tool(state: MessagesState):
    return "fallback" if state["messages"][-1].status == "error" else END

def fallback(state: MessagesState):
    # The model sent unusable values, so answer the user's own question directly
    return {"messages": [AIMessage(show(state["messages"][0].content))]}

graph = StateGraph(MessagesState)
graph.add_node("choose_tool", choose_tool)
graph.add_node("tools", ToolNode(TOOLS))
graph.add_node("refuse", refuse)
graph.add_node("fallback", fallback)
graph.add_edge(START, "choose_tool")
graph.add_conditional_edges("choose_tool", route, ["tools", "refuse"])
graph.add_conditional_edges("tools", after_tool, ["fallback", END])
graph.add_edge("fallback", END)
graph.add_edge("refuse", END)
app = graph.compile()

if __name__ == "__main__":
    question = input("Ask a question: ")
    result = app.invoke({"messages": [("user", question)]})
    for message in result["messages"]:
        for call in getattr(message, "tool_calls", []):
            print("Tool:", call["name"], call["args"])
    print(result["messages"][-1].content)