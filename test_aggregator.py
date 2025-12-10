from app.agents.aggregator import AggregatorAgent
from app.schemas.models import SummarizedSource

# Fake summarized data to test aggregation
samples = [
    SummarizedSource(
        title="Source A",
        url="http://example.com/a",
        summary="Agentic AI enables autonomous goal pursuit and tool use.",
        citation=""
    ),
    SummarizedSource(
        title="Source B",
        url="http://example.com/b",
        summary="Agentic AI systems can plan, act, and reflect in multi-step tasks.",
        citation=""
    )
]

agent = AggregatorAgent()
output = agent.aggregate(samples)

print(output)
