"""Общие фикстуры pytest для синхронных тестов."""
import pytest
from fastapi.testclient import TestClient

from main import app, reset_state


@pytest.fixture(autouse=True)
def _isolate_state():
    """Сбрасываем in-memory БД до и после каждого теста."""
    reset_state()
    yield
    reset_state()


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)
