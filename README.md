# Multi-Agent Research Assistant

Production-style async AI research backend using FastAPI + LangGraph.

## Features
- Multi-agent workflow
- Tavily web search
- Fact checking
- Markdown report generation
- FastAPI API
- Docker support
- Async execution
- Typed models
- Tests

## Run

```bash
cp .env.example .env
pip install -r requirements.txt
uvicorn api.main:app --reload
```

## API

POST /research

```json
{
  "query": "Future of fusion energy"
}
```
