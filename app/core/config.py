"""
Configuration settings for the Multimodal AI Agent Platform.

Uses pydantic-settings for environment variable management and validation.
"""

from pydantic_settings import BaseSettings
from pydantic import Field
from typing import List, Optional
import os


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Application
    APP_NAME: str = "Multimodal AI Agent Platform"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    ENVIRONMENT: str = "development"  # development, staging, production
    
    # API Server
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    WORKERS: int = 4
    RELOAD: bool = True
    
    # Security
    SECRET_KEY: str = Field(default="change-me-in-production", description="Secret key for JWT")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    API_KEY_HEADER: str = "X-API-Key"
    
    # Database - PostgreSQL
    DATABASE_URL: str = Field(
        default="postgresql://postgres:postgres@localhost:5432/agent_platform",
        description="PostgreSQL connection string"
    )
    DB_POOL_SIZE: int = 10
    DB_MAX_OVERFLOW: int = 20
    
    # Redis
    REDIS_URL: str = Field(
        default="redis://localhost:6379/0",
        description="Redis connection string"
    )
    REDIS_CACHE_TTL: int = 3600  # seconds
    
    # Vector Database
    VECTOR_DB_TYPE: str = "qdrant"  # qdrant, faiss, chroma, milvus
    QDRANT_URL: str = "http://localhost:6333"
    QDRANT_API_KEY: Optional[str] = None
    FAISS_INDEX_PATH: str = "./data/faiss_index"
    CHROMA_PERSIST_DIR: str = "./data/chroma"
    
    # LLM Configuration
    LLM_PROVIDER: str = "openai"  # openai, anthropic, ollama, vllm
    LLM_MODEL: str = "gpt-4-turbo-preview"
    LLM_API_KEY: Optional[str] = None
    LLM_BASE_URL: Optional[str] = None  # For custom endpoints (Ollama, vLLM)
    LLM_TEMPERATURE: float = 0.7
    LLM_MAX_TOKENS: int = 4096
    LLM_TIMEOUT: int = 60  # seconds
    
    # Embedding Model
    EMBEDDING_MODEL: str = "text-embedding-ada-002"
    EMBEDDING_DIMENSION: int = 1536
    
    # RAG Configuration
    RAG_CHUNK_SIZE: int = 1000
    RAG_CHUNK_OVERLAP: int = 200
    RAG_TOP_K: int = 5
    RAG_SCORE_THRESHOLD: float = 0.7
    
    # Safety & Moderation
    SAFETY_ENABLED: bool = True
    PII_REDACTION_ENABLED: bool = True
    INJECTION_DETECTION_ENABLED: bool = True
    CONTENT_MODERATION_ENABLED: bool = True
    MAX_INPUT_LENGTH: int = 10000  # characters
    
    # Tool Permissions
    TOOL_WHITELIST: List[str] = [
        "web_search",
        "content_extractor",
        "code_interpreter",
        "file_reader",
        "file_writer",
        "database_query",
        "image_generator",
        "text_to_speech"
    ]
    HIGH_RISK_TOOLS: List[str] = ["send_email", "calendar_event", "database_write"]
    REQUIRE_HUMAN_APPROVAL: bool = True
    
    # Rate Limiting
    RATE_LIMIT_REQUESTS_PER_HOUR: int = 100
    RATE_LIMIT_UPLOAD_MAX_MB: int = 50
    RATE_LIMIT_CONCURRENT_TASKS: int = 5
    
    # Monitoring & Observability
    OTEL_EXPORTER_OTLP_ENDPOINT: Optional[str] = None
    SENTRY_DSN: Optional[str] = None
    LOG_LEVEL: str = "INFO"  # DEBUG, INFO, WARNING, ERROR, CRITICAL
    ENABLE_TRACING: bool = True
    ENABLE_METRICS: bool = True
    
    # File Storage
    STORAGE_TYPE: str = "local"  # local, s3, gcs
    STORAGE_PATH: str = "./data/storage"
    S3_BUCKET: Optional[str] = None
    S3_REGION: Optional[str] = None
    
    # Queue (Celery)
    CELERY_BROKER_URL: str = "redis://localhost:6379/1"
    CELERY_RESULT_BACKEND: str = "redis://localhost:6379/2"
    
    # Cost Control
    MAX_COST_PER_TASK_USD: float = 1.00
    TOKEN_BUDGET_PER_REQUEST: int = 10000
    ENABLE_CACHING: bool = True
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True


# Global settings instance
settings = Settings()


def get_settings() -> Settings:
    """Get the global settings instance."""
    return settings
