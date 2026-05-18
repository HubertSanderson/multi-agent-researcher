from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI

from utils.logger import logger

PROMPT = '''
Fact-check the summary.
Return:
- important claims
- confidence levels
- unsupported claims
'''


async def run_fact_checker_agent(state: dict) -> dict:
    llm = ChatOpenAI(
        model=state["model"],
        temperature=0,
        timeout=60,
        max_retries=3,
    )

    messages = [
        SystemMessage(content=PROMPT),
        HumanMessage(content=state["summary"]),
    ]

    try:
        response = await llm.ainvoke(messages)
        return {**state, "fact_check": response.content}

    except Exception as error:
        logger.exception(error)
        return {**state, "fact_check": "Fact check failed."}
