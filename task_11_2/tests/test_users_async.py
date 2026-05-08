"""Асинхронные модульные тесты с pytest-asyncio + httpx + Faker."""
import pytest
from faker import Faker
from httpx import AsyncClient

fake = Faker()


def random_user_payload() -> dict:
    """Faker-генератор валидной нагрузки для POST /users."""
    return {
        "username": fake.user_name(),
        "age": fake.random_int(min=1, max=100),
    }


class TestUsersAsync:
    @pytest.mark.asyncio
    async def test_create_user_returns_201_and_valid_structure(
        self, client: AsyncClient
    ):
        payload = random_user_payload()
        response = await client.post("/users", json=payload)
        assert response.status_code == 201
        data = response.json()
        assert set(data.keys()) == {"id", "username", "age"}
        assert isinstance(data["id"], int) and data["id"] >= 1
        assert data["username"] == payload["username"]
        assert data["age"] == payload["age"]

    @pytest.mark.asyncio
    async def test_get_existing_user_returns_200(self, client: AsyncClient):
        payload = random_user_payload()
        created = (await client.post("/users", json=payload)).json()

        r = await client.get(f"/users/{created['id']}")
        assert r.status_code == 200
        assert r.json() == created

    @pytest.mark.asyncio
    async def test_get_missing_user_returns_404(self, client: AsyncClient):
        r = await client.get(f"/users/{fake.random_int(min=10_000, max=99_999)}")
        assert r.status_code == 404
        assert r.json() == {"detail": "User not found"}

    @pytest.mark.asyncio
    async def test_delete_existing_user_returns_204(
        self, client: AsyncClient
    ):
        created = (
            await client.post("/users", json=random_user_payload())
        ).json()

        r = await client.delete(f"/users/{created['id']}")
        assert r.status_code == 204
        # последующий GET — 404
        assert (await client.get(f"/users/{created['id']}")).status_code == 404

    @pytest.mark.asyncio
    async def test_delete_twice_returns_404_on_second_call(
        self, client: AsyncClient
    ):
        created = (
            await client.post("/users", json=random_user_payload())
        ).json()
        first = await client.delete(f"/users/{created['id']}")
        assert first.status_code == 204

        second = await client.delete(f"/users/{created['id']}")
        assert second.status_code == 404
        assert second.json() == {"detail": "User not found"}


class TestEdgeCases:
    @pytest.mark.asyncio
    @pytest.mark.parametrize("age", [0, 1, 18, 99, 150])
    async def test_create_user_accepts_various_ages(
        self, client: AsyncClient, age: int
    ):
        payload = {"username": fake.user_name(), "age": age}
        r = await client.post("/users", json=payload)
        assert r.status_code == 201

    @pytest.mark.asyncio
    async def test_create_user_rejects_non_int_age(self, client: AsyncClient):
        r = await client.post(
            "/users", json={"username": fake.user_name(), "age": "old"}
        )
        assert r.status_code == 422

    @pytest.mark.asyncio
    async def test_state_isolation_between_tests_first(
        self, client: AsyncClient
    ):
        await client.post("/users", json=random_user_payload())
        # id == 1 после reset_state
        assert (await client.get("/users/1")).status_code == 200

    @pytest.mark.asyncio
    async def test_state_isolation_between_tests_second(
        self, client: AsyncClient
    ):
        # новый тест — состояние очищено
        assert (await client.get("/users/1")).status_code == 404
