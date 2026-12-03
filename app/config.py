from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AI Customer Feedback Analyzer"
    database_url: str = "sqlite:///./feedback_analyzer.db"

    ollama_host: str = "http://localhost:11434"

    ollama_model: str = "gemma3:1b"

    ollama_fallback_model: str = "gemma3:1b"


settings = Settings()