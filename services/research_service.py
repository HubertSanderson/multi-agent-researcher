from graph.research_graph import build_graph

graph = build_graph()


async def generate_research(query: str, model: str):
    state = {
        "query": query,
        "model": model,
        "search_results": [],
        "summary": "",
        "fact_check": "",
        "report": "",
    }

    result = await graph.ainvoke(state)

    return result["report"]
