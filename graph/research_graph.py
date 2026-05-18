from typing import Any, TypedDict

from langgraph.graph import END, START, StateGraph

from agents.search_agent import run_search_agent
from agents.summarizer_agent import run_summarizer_agent
from agents.fact_checker_agent import run_fact_checker_agent
from agents.writer_agent import run_writer_agent


class ResearchState(TypedDict):
    query: str
    model: str
    search_results: list[dict[str, Any]]
    summary: str
    fact_check: str
    report: str


def build_graph():
    graph = StateGraph(ResearchState)

    graph.add_node("search", run_search_agent)
    graph.add_node("summarize", run_summarizer_agent)
    graph.add_node("fact_check", run_fact_checker_agent)
    graph.add_node("write", run_writer_agent)

    graph.add_edge(START, "search")
    graph.add_edge("search", "summarize")
    graph.add_edge("summarize", "fact_check")
    graph.add_edge("fact_check", "write")
    graph.add_edge("write", END)

    return graph.compile()
