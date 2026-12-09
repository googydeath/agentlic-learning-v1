from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

REPO_ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=REPO_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    ollama_host_base: str = "http://localhost:11434"
    local_chat_model: str = "gemma4:12b"
    local_embed_model: str = "nomic-embed-text"

    litellm_master_key: str = "sk-local-dev-master"
    litellm_base_url: str = "http://localhost:4000/v1"

    database_url: str = "postgresql://agent:agent@localhost:5432/agent_platform"
    redis_url: str = "redis://localhost:6379/0"
    otel_exporter_otlp_endpoint: str = "http://localhost:6006/v1/traces"
    phoenix_url: str = "http://localhost:6006"

    gemini_api_key: str = ""
    groq_api_key: str = ""
    openrouter_api_key: str = ""
    mistral_api_key: str = ""


settings = Settings()
