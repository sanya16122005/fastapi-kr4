"""Модульные тесты для трёх эндпоинтов /users."""
import pytest
from fastapi.testclient import TestClient


class TestCreateUser:
    def test_create_user_returns_201_and_payload(self, client: TestClient):
        response = client.post(
            "/users", json={"username": "alice", "age": 30}
        )
        assert response.status_code == 201
        data = response.json()
        assert data == {"id": 1, "username": "alice", "age": 30}

    def test_create_multiple_users_assigns_incremental_ids(
        self, client: TestClient
    ):
        ids = []
        for name in ("alice", "bob", "carol"):
            r = client.post("/users", json={"username": name, "age": 25})
            assert r.status_code == 201
            ids.append(r.json()["id"])
        assert ids == [1, 2, 3]

    @pytest.mark.parametrize(
        "payload",
        [
            {},                                    # пусто
            {"username": "x"},                     # нет age
            {"age": 20},                           # нет username
            {"username": "x", "age": "not-int"},   # не-число
        ],
    )
    def test_invalid_payload_returns_422(
        self, client: TestClient, payload
    ):
        assert client.post("/users", json=payload).status_code == 422


class TestGetUser:
    def test_get_existing_user(self, client: TestClient):
        client.post("/users", json={"username": "alice", "age": 30})
        r = client.get("/users/1")
        assert r.status_code == 200
        assert r.json()["username"] == "alice"

    def test_get_missing_user_returns_404(self, client: TestClient):
        r = client.get("/users/999")
        assert r.status_code == 404
        assert r.json() == {"detail": "User not found"}


class TestDeleteUser:
    def test_delete_existing_user(self, client: TestClient):
        client.post("/users", json={"username": "alice", "age": 30})
        r = client.delete("/users/1")
        assert r.status_code == 204
        # после удаления — 404
        assert client.get("/users/1").status_code == 404

    def test_delete_missing_user_returns_404(self, client: TestClient):
        r = client.delete("/users/12345")
        assert r.status_code == 404


class TestStateIsolation:
    """Проверяем, что фикстура _isolate_state действительно изолирует тесты."""

    def test_first_test_creates_user(self, client: TestClient):
        client.post("/users", json={"username": "x", "age": 20})
        assert client.get("/users/1").status_code == 200

    def test_second_test_starts_clean(self, client: TestClient):
        # после предыдущего теста состояние должно быть очищено
        assert client.get("/users/1").status_code == 404
