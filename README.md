# Контрольная работа №4 — Технологии разработки серверных приложений

FastAPI: миграции БД, обработка ошибок, валидация, тесты.

## Структура

```
fastapi-kr4/
├── task_9_1/    Alembic + SQLAlchemy: миграции таблицы Product
├── task_10_1/   Кастомные исключения и обработчики ошибок
├── task_10_2/   Валидация Pydantic + кастомный handler 422
├── task_11_1/   Синхронные тесты (pytest + TestClient)
└── task_11_2/   Асинхронные тесты (pytest-asyncio + httpx + Faker)
```

## Общий запуск

В каждой папке-задании свой `requirements.txt` и свой `README.md`.

```bash
cd task_9_1
python -m venv .venv

# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

pip install -r requirements.txt
```

Дальше — по инструкции из `README.md` конкретного задания.

## Открытие в VS Code

```bash
code .
```

Полезные расширения:
- **Python** + **Pylance**
- **SQLite Viewer** — для просмотра `products.db` в задании 9.1
- **Thunder Client** — удобная альтернатива `curl`

В каждой подпапке после создания venv выберите интерпретатор через
`Ctrl+Shift+P → Python: Select Interpreter → .venv/bin/python`.

## Запуск тестов

Задания 11.1 и 11.2 — это уже законченные наборы тестов:

```bash
cd task_11_1 && pytest      # синхронные
cd task_11_2 && pytest      # асинхронные
```
