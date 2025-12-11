import sys
from app.orchestrator.research_orchestrator import ResearchOrchestrator

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python research.py \"your research question\"")
        sys.exit(1)

    query = sys.argv[1]
    orchestrator = ResearchOrchestrator()

    result = orchestrator.run(query)
    print("\n=== FINAL RESEARCH REPORT ===\n")
    print(result["final_report"])
