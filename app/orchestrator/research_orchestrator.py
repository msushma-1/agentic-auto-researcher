from app.orchestrator.report_formatter import ReportFormatter
from app.agents.search_tool import SearchTool
from app.agents.summarizer import SummarizerAgent
from app.agents.aggregator import AggregatorAgent
from app.services.llm_client import LLMClient
from app.config import settings


class ResearchOrchestrator:
    """
    Central pipeline that coordinates:
    1. Searching the web
    2. Summarizing each source
    3. Aggregating all summaries into a final report
    """

    def __init__(self):
        self.search_agent = SearchTool()
        self.llm = LLMClient(model=settings.OLLAMA_MODEL)
        self.summarizer_agent = SummarizerAgent(self.llm)
        self.aggregator_agent = AggregatorAgent(self.llm)

    def run(self, query: str):
        print(f"\n[1] Searching for: {query}")
        results = self.search_agent.search(query, num=settings.MAX_SEARCH_RESULTS)

        if not results:
            return {"error": "No results found."}

        print(f"[2] {len(results)} results found. Summarizing each source...")
        summaries = self.summarizer_agent.summarize_batch(results)

        print("[3] Aggregating summaries into final research report...")
        final_report_json = self.aggregator_agent.aggregate(summaries)

        print("[4] Formatting output (ChatGPT/Perplexity style)...")
        formatted_report = ReportFormatter.format_pretty(
            query=query,
            final_json=final_report_json,
            summaries=summaries
        )

        return {
            "query": query,
            "sources": summaries,
            "final_report_raw_json": final_report_json,
            "final_pretty_report": formatted_report
        }
