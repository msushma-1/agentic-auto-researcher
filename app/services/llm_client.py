import json
import subprocess
import requests
from typing import Optional
from ..config import settings

class LLMClient:
    def __init__(self, model: Optional[str] = None):
        self.model = model or settings.OLLAMA_MODEL

    def _ollama_http_generate(self, prompt: str, max_tokens: int = 512, temperature: float = 0.0) -> str:
        """
        Supports streaming API in Ollama >= 0.1.29.
        """
        try:
            url = "http://localhost:11434/api/generate"
            payload = {
                "model": self.model,
                "prompt": prompt,
                "options": {
                    "temperature": temperature,
                    "num_predict": max_tokens,
                }
            }

            resp = requests.post(url, json=payload, stream=True, timeout=60)
            resp.raise_for_status()

            full_text = ""

            # Ollama returns streaming lines of JSON
            for line in resp.iter_lines():
                if not line:
                    continue
                data = json.loads(line.decode("utf-8"))
                if "response" in data:
                    full_text += data["response"]
                if data.get("done"):
                    break
            
            return full_text.strip()

        except Exception as exc:
            raise RuntimeError(f"Ollama HTTP generate failed: {exc}") from exc

    def _ollama_cli_generate(self, prompt: str, max_tokens: int = 512, temperature: float = 0.0) -> str:
        """
        Modern CLI format: ollama generate MODEL -p PROMPT --format json
        """
        try:
            cmd = [
                "ollama", "generate", self.model,
                "-p", prompt,
                "--format", "json"
            ]
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            proc.check_returncode()

            try:
                data = json.loads(proc.stdout)
                return data.get("response", proc.stdout)
            except:
                return proc.stdout.strip()

        except Exception as exc:
            raise RuntimeError(f"Ollama CLI generate failed: {exc}") from exc

    def generate(self, prompt: str, max_tokens: int = 512, temperature: float = 0.0) -> str:
        """
        Try HTTP first; fallback to CLI.
        """
        try:
            return self._ollama_http_generate(prompt, max_tokens=max_tokens, temperature=temperature)
        except Exception:
            if settings.OLLAMA_CLI_FALLBACK:
                return self._ollama_cli_generate(prompt, max_tokens=max_tokens, temperature=temperature)
            raise
