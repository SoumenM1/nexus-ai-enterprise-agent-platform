from langgraph.graph import StateGraph, END

from app.agents.state import AgentState
from app.agents.knowledge_agent import knowledge_answer
from app.agents.analytics_agent import analytics_answer
from app.agents.action_agent import action_answer


def route_node(state: AgentState) -> AgentState:
    question = state["question"].lower()

    if any(
        word in question
        for word in ["analytics", "revenue", "sales", "metric", "report"]
    ):
        selected_route = "analytics"

    elif any(
        word in question
        for word in ["create ticket", "send", "update", "execute", "action"]
    ):
        selected_route = "action"

    else:
        selected_route = "knowledge"

    return {"route": selected_route}


async def knowledge_node(state: AgentState):
    answer = await knowledge_answer(state["question"], state.get("context", ""))
    return {"answer": answer}


async def analytics_node(state: AgentState):
    answer = await analytics_answer(state["question"])
    return {"answer": answer}


async def action_node(state: AgentState):
    answer = await action_answer(state["question"])
    return {"answer": answer}


def choose_route(state: AgentState):
    return state["route"]


# Build the LangGraph workflow
builder = StateGraph(AgentState)

# Use a node name different from the state field "route"
builder.add_node("intent_classifier", route_node)

builder.add_node("knowledge", knowledge_node)
builder.add_node("analytics", analytics_node)
builder.add_node("action", action_node)

builder.set_entry_point("intent_classifier")

builder.add_conditional_edges(
    "intent_classifier",
    choose_route,
    {
        "knowledge": "knowledge",
        "analytics": "analytics",
        "action": "action",
    },
)

builder.add_edge("knowledge", END)
builder.add_edge("analytics", END)
builder.add_edge("action", END)

agent_graph = builder.compile()


async def run_agent(question: str, context: str = "", citations: list | None = None):
    result = await agent_graph.ainvoke(
        {"question": question, "context": context, "citations": citations or []}
    )

    return (result.get("answer", ""), result.get("route", "knowledge"))
