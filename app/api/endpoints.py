from fastapi import APIRouter, HTTPException
from ..schemas.models import ResearchRequest, ResearchResponse
from ..services.llm_client import LLMClient
from ..agents.search_tool import SearchTool
from ..agents.summarizer import SummarizerAgent
from ..agents.citation_generator import CitationGenerator
from ..agents.task_planner import TaskPlanner
from ..config import settings

router = APIRouter()

@router.post("/research", response_model=ResearchResponse)
def run_research(req: ResearchRequest):
    # Init components
    llm = LLMClient()
    search = SearchTool(api_key=settings.SERPAPI_API_KEY)
    summarizer = SummarizerAgent(llm)
    citer = CitationGenerator()
    planner = TaskPlanner(llm)

    # 1) Planner
    try:
        plan_text = planner.plan(req.query)
    except Exception as e:
        plan_text = f"Planner failed: {e}"

    # 2) Search
    try:
        results = search.search(req.query, num=min(req.num_results, settings.MAX_SEARCH_RESULTS))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Search failed: {e}")

    if not results:
        raise HTTPException(status_code=404, detail="No search results found")

    # 3) Summarize each
    summarized = summarizer.summarize_batch(results)
    summarized = [citer.enrich(s, style="apa") for s in summarized]

    return ResearchResponse(query=req.query, top_findings=summarized, planner_notes=plan_text)
