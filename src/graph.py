from langgraph.graph import END, START, StateGraph

from src.nodes.answer import answer
from src.nodes.classify import classify
from src.nodes.handoff import handoff
from src.nodes.search import search
from src.state import State


def build_graph():
    g = StateGraph(State)
    g.add_node("classify", classify)
    g.add_node("faq", answer)
    g.add_node("search", search)
    g.add_node("handoff", handoff)

    g.add_edge(START, "classify")
    g.add_conditional_edges("classify", lambda s: s["category"],
                            {"company": "faq", "general": "search", "human": "handoff"})
    for node in ("faq", "search"):
        g.add_conditional_edges(node, lambda s: "done" if s["answer"] else "handoff",
                                {"done": END, "handoff": "handoff"})
    g.add_edge("handoff", END)
    return g.compile()


graph = build_graph()
