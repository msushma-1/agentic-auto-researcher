import subprocess
import json
import requests
from typing import Optional
from . import config
from ..config import settings

class LLMClient:
    def __init__(self, model: Optional[str] = None):
        self.model = model or settings.OLLAMA_MODEL

    def _ollama_cli_generate(self, prompt: str, max_tokens: int = 512, temperature: float = 0.0) -> str:
        try:
            cmd = ["ollama", "generate", self.model, "--prompt", prompt, "--json"]
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            proc.check_returncode()
            out = proc.stdout.strip()
            try:
                data = json.loads(out)
                if isinstance(data, dict) and "response" in data:
                    return data["response"]
            except Exception:
                # If not JSON, return raw output
                return out
            return out
        except Exception as exc:
            raise RuntimeError(f"Ollama CLI generate failed: {exc}") from exc

    def _ollama_http_generate(self, prompt: str, max_tokens: int = 512, temperature: float = 0.0) -> str:
        # If user runs Ollama HTTP API (e.g., at http://localhost:11434), send request.
        try:
            url = "http://localhost:11434/api/generate"
            payload = {
                "model": self.model,
                "prompt": prompt,
                "max_tokens": max_tokens,
                "temperature": temperature
            }
            resp = requests.post(url, json=payload, timeout=15)
            resp.raise_for_status()
            data = resp.json()
            # format depends on Ollama version; try some common keys
            if "result" in data and isinstance(data["result"], dict):
                return data["result"].get("content", "") or json.dumps(data["result"])
            if "content" in data:
                return data["content"]
            if "response" in data:
                return data["response"]
            return json.dumps(data)
        except Exception as exc:
            raise RuntimeError(f"Ollama HTTP generate failed: {exc}") from exc

    def generate(self, prompt: str, max_tokens: int = 512, temperature: float = 0.0) -> str:
        try:
            return self._ollama_http_generate(prompt, max_tokens=max_tokens, temperature=temperature)
        except Exception:
            if settings.OLLAMA_CLI_FALLBACK:
                try:
                    return self._ollama_cli_generate(prompt, max_tokens=max_tokens, temperature=temperature)
                except Exception as e:
                    raise RuntimeError(f"Both Ollama HTTP and CLI generation failed: {e}") from e
            raise
