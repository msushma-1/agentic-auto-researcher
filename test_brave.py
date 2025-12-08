from app.agents.search_tool import SearchTool

tool = SearchTool()
results = tool.search("Latest research on Agentic AI", 3)

for r in results:
    print(r.title, "-", r.url)
