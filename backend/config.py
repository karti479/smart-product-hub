import os
from typing import Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings from environment variables"""
    
    # API Configuration
    API_TITLE: str = "Smart Product Knowledge Hub API"
    API_VERSION: str = "1.0.0"
    DEBUG: bool = os.getenv("DEBUG", "False") == "True"
    
    # LLM Configuration
    ANTHROPIC_API_KEY: str = os.getenv("ANTHROPIC_API_KEY", "")
    MODEL_NAME: str = "claude-3-5-sonnet-20241022"
    
    # Vector Database
    CHROMA_DB_PATH: str = "./chroma_db"
    EMBEDDING_MODEL: str = "all-MiniLM-L6-v2"
    
    # RAG Configuration
    MAX_CONTEXT_LENGTH: int = 4000
    TOP_K_DOCUMENTS: int = 5
    SIMILARITY_THRESHOLD: float = 0.3
    
    # MCP Configuration
    ENABLE_MCP: bool = True
    MCP_TIMEOUT: int = 30
    
    # CORS (Allow all origins for demo/development - restrict in production)
    ALLOWED_ORIGINS: list = ["*"]  # For production: ["https://yourdomain.com"]
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
