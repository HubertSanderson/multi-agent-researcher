import json

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI

from utils.logger import logger

PROMPT = '''
Summarize the research findings clearly.
Include:
- Executive summary
- Main findings
- Technical analysis
'''


async def run_summarizer_agent(state: dict) -> dict:
    llm = ChatOpenAI(
        model=state["model"],
        temperature=0.2,
        timeout=60,
        max_retries=3,
    )

    raw = json.dumps(state["search_results"][:5], indent=2)

    messages = [
        SystemMessage(content=PROMPT),
        HumanMessage(content=raw),
    ]

    try:
        response = await llm.ainvoke(messages)
        return {**state, "summary": response.content}

    except Exception as error:
        logger.exception(error)
        return {**state, "summary": "Summary failed."}
