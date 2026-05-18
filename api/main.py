from fastapi import FastAPI, HTTPException

from core.config import settings
from core.models import ResearchRequest, ResearchResponse
from services.research_service import generate_research

app = FastAPI(title="Multi-Agent Research API")


@app.get("/health")
async def health():
    return {
        "status": "ok",
        "model": settings.openai_model,
    }


@app.post("/research", response_model=ResearchResponse)
async def research(request: ResearchRequest):
    try:
        report = await generate_research(
            query=request.query,
            model=request.model,
        )

        return ResearchResponse(
            query=request.query,
            report=report,
        )

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))
