from dotenv import load_dotenv
load_dotenv()   # <-- THIS loads your .env file

from pydantic import BaseSettings

class Settings(BaseSettings):
    OLLAMA_MODEL: str = "llama2"
    OLLAMA_CLI_FALLBACK: bool = True

    BRAVE_API_KEY: str | None = None     # <-- ADD THIS
    SERPAPI_API_KEY: str | None = None

    DEFAULT_SEARCH_ENGINE: str = "brave"  # <-- UPDATE DEFAULT
    MAX_SEARCH_RESULTS: int = 5
    REQUEST_TIMEOUT: int = 10

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
