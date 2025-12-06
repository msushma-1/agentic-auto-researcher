from pydantic import BaseModel, AnyUrl
from typing import List, Optional

class SearchResult(BaseModel):
    title: str
    snippet: Optional[str]
    url: AnyUrl
    source: Optional[str] = None

class SummarizedSource(BaseModel):
    title: str
    url: AnyUrl
    summary: str
    citation: Optional[str] = None

class ResearchRequest(BaseModel):
    query: str
    num_results: int = 5

class ResearchResponse(BaseModel):
    query: str
    top_findings: List[SummarizedSource]
    planner_notes: Optional[str] = None
