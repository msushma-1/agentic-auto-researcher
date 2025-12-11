from app.orchestrator.research_orchestrator import ResearchOrchestrator
import sys

def main():
    if len(sys.argv) < 2:
        print("Usage: python research.py \"your research question\"")
        return

    query = " ".join(sys.argv[1:])
    
    orchestrator = ResearchOrchestrator()
    result = orchestrator.run(query)

    print("\n=== FINAL AUTONOMOUS RESEARCH REPORT ===\n")
    print(result["final_pretty_report"])

if __name__ == "__main__":
    main()
