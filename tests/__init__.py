"""
Pytest configuration and test utilities.
"""

import pytest
from typing import Generator
from fastapi.testclient import TestClient


@pytest.fixture(scope="session")
def client() -> Generator[TestClient, None, None]:
    """Create a test client for the FastAPI application."""
    from app.main import app
    
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def sample_user_data():
    """Sample user data for testing."""
    return {
        "email": "test@example.com",
        "name": "Test User"
    }


@pytest.fixture
def sample_task_data():
    """Sample task data for testing."""
    return {
        "goal": "Research electric cars under $40,000",
        "attachments": []
    }


@pytest.fixture
def sample_document():
    """Sample document content for RAG testing."""
    return {
        "title": "Electric Vehicles 2024 Guide",
        "content": """
        Electric vehicles (EVs) are becoming increasingly popular.
        The average price of an EV in 2024 is around $45,000.
        However, there are several models available under $40,000:
        
        1. Model A - $35,000, Range: 250 miles
        2. Model B - $38,000, Range: 280 miles
        3. Model C - $39,500, Range: 300 miles
        
        Government incentives can reduce the effective price by up to $7,500.
        """
    }
