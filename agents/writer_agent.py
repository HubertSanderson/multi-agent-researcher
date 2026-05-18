from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI

from utils.logger import logger

PROMPT = '''
Write a polished Markdown research report.
Include:
- Executive Summary
- Findings
- Analysis
- Fact-Check Notes
- Sources
'''


async def run_writer_agent(state: dict) -> dict:
    llm = ChatOpenAI(
        model=state["model"],
        temperature=0.3,
        timeout=60,
        max_retries=3,
    )

    sources = [
        item["url"]
        for item in state["search_results"]
        if isinstance(item, dict) and item.get("url")
    ]

    source_text = "\n".join(sorted(set(sources)))

    messages = [
        SystemMessage(content=PROMPT),
        HumanMessage(
            content=f'''
Summary:
{state["summary"]}

Fact Check:
{state["fact_check"]}

Sources:
{source_text}
'''
        ),
    ]

    try:
        response = await llm.ainvoke(messages)
        return {**state, "report": response.content}

    except Exception as error:
        logger.exception(error)
        return {**state, "report": "Report generation failed."}
