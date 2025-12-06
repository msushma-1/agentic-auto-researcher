from pydantic import BaseSettings

class Settings(BaseSettings):
    OLLAMA_MODEL: str = "llama2"  
    OLLAMA_CLI_FALLBACK: bool = True  
    SERPAPI_API_KEY: str | None = None
    DEFAULT_SEARCH_ENGINE: str = "serpapi"
    MAX_SEARCH_RESULTS: int = 5
    REQUEST_TIMEOUT: int = 10

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
