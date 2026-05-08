"""Асинхронные фикстуры: httpx.AsyncClient + ASGITransport, чистый state."""
import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient

from main import app, reset_state


@pytest.fixture(autouse=True)
def _isolate_state():
    """Сброс in-memory БД до и после каждого теста."""
    reset_state()
    yield
    reset_state()


@pytest_asyncio.fixture
async def client():
    """
    AsyncClient, ходящий в приложение напрямую через ASGITransport,
    без поднятия uvicorn.
    """
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
