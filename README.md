# Agentic Auto-Researcher (Ollama backend)

Agentic Auto-Researcher is a modular research assistant that:
- Searches the web (via SerpAPI by default),
- Summarizes web pages using a local Ollama model,
- Produces simple APA-like citations,
- Plans research tasks using the same LLM.

This project demonstrates: agent orchestration, LLM integration (local), FastAPI deployment readiness, and production-minded architecture.

## Quickstart (local)

1. Install Ollama and download a model (follow Ollama docs): https://ollama.com/docs/
2. Clone this repo and create `.env` from `.env.example`.
3. Install Python deps:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
