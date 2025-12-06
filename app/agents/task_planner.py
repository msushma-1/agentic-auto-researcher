from ..services.llm_client import LLMClient

class TaskPlanner:
    def __init__(self, llm: LLMClient):
        self.llm = llm

    def plan(self, query: str) -> str:
        prompt = (
            "You are an expert research task planner. Break the following research query into 4-6 numbered tasks, "
            "each one short, with an approximate time estimate (minutes). Provide output as plain text.\n\n"
            f"Query: {query}\n\nPlan:"
        )
        return self.llm.generate(prompt, max_tokens=300, temperature=0.0)
