# Задание 11.1 — Модульные тесты с pytest + TestClient

Приложение из 3 эндпоинтов (`POST /users`, `GET /users/{id}`,
`DELETE /users/{id}`) и набор синхронных тестов на pytest.

## Структура

```
task_11_1/
├── main.py
├── pytest.ini
├── requirements.txt
└── tests/
    ├── __init__.py
    ├── conftest.py
    └── test_users.py
```

## Запуск

```bash
pip install -r requirements.txt

# Тесты
pytest

# (опционально) приложение
uvicorn main:app --reload
```

Ожидаемый результат — все тесты `passed`.

## Что покрывается

- **TestCreateUser** — успех, инкремент `id`, параметризованные кейсы 422.
- **TestGetUser** — существующий и отсутствующий пользователь.
- **TestDeleteUser** — удаление, повторное удаление 404.
- **TestStateIsolation** — проверяет, что фикстура `_isolate_state`
  действительно сбрасывает БД между тестами.

## Изоляция состояния

В `main.py` есть функция `reset_state()`, которая чистит `db` и сбрасывает
счётчик `id`. Фикстура `_isolate_state` в `conftest.py` помечена
`autouse=True` и вызывается до и после каждого теста.
