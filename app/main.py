from fastapi import FastAPI
from .api.endpoints import router

app = FastAPI(title="Agentic Auto-Researcher (Ollama backend)")
app.include_router(router, prefix="/api")

@app.get("/")
async def root():
    return {"status": "ok", "service": "Agentic Auto-Researcher"}
