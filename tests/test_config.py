"""
Configuration tests.

Tests for settings loading and validation.
"""

import os
from app.core.config import Settings


def test_default_settings():
    """Test that default settings are loaded correctly."""
    settings = Settings()
    
    assert settings.APP_NAME == "Multimodal AI Agent Platform"
    assert settings.DEBUG is False
    assert settings.PORT == 8000
    assert settings.LLM_TEMPERATURE == 0.7
    assert settings.RAG_TOP_K == 5


def test_settings_from_env(monkeypatch):
    """Test that settings can be overridden via environment variables."""
    monkeypatch.setenv("DEBUG", "true")
    monkeypatch.setenv("PORT", "9000")
    monkeypatch.setenv("LLM_MODEL", "test-model")
    
    settings = Settings()
    
    assert settings.DEBUG is True
    assert settings.PORT == 9000
    assert settings.LLM_MODEL == "test-model"


def test_safety_settings():
    """Test safety-related settings."""
    settings = Settings()
    
    assert settings.SAFETY_ENABLED is True
    assert settings.PII_REDACTION_ENABLED is True
    assert len(settings.TOOL_WHITELIST) > 0
    assert len(settings.HIGH_RISK_TOOLS) > 0


def test_database_settings():
    """Test database configuration."""
    settings = Settings()
    
    assert "postgresql" in settings.DATABASE_URL
    assert "redis" in settings.REDIS_URL.lower()
    assert settings.DB_POOL_SIZE > 0


def test_rag_settings():
    """Test RAG configuration."""
    settings = Settings()
    
    assert settings.RAG_CHUNK_SIZE > 0
    assert settings.RAG_CHUNK_OVERLAP >= 0
    assert settings.RAG_TOP_K > 0
    assert 0 <= settings.RAG_SCORE_THRESHOLD <= 1
