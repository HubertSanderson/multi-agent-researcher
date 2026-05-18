from pydantic import BaseModel, Field


class ResearchRequest(BaseModel):
    query: str = Field(min_length=3)
    model: str = "gpt-4o"


class ResearchResponse(BaseModel):
    query: str
    report: str
