import asyncio

from tools.web_tools import get_search_tool
from utils.logger import logger


async def run_search_agent(state: dict) -> dict:
    logger.info("[Search] searching")

    tool = get_search_tool()

    try:
        results = await asyncio.to_thread(
            tool.invoke,
            {"query": state["query"]},
        )

        return {**state, "search_results": results}

    except Exception as error:
        logger.exception(error)
        return {**state, "search_results": []}
