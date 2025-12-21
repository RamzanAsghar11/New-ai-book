from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # Qdrant settings
    qdrant_url: str
    qdrant_api_key: Optional[str] = None
    qdrant_collection_name: str = "rag_chatbot_content"

    # API Keys
    cohere_api_key: str
    openai_api_key: str
    gemini_api_key: str

    # Server settings
    backend_port: int = 8000
    backend_host: str = "0.0.0.0"

    class Config:
        env_file = ".env"


# Create settings instance
settings = Settings()