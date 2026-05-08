# Задание 9.1 — Alembic миграции

SQLAlchemy + Alembic + SQLite. Демонстрация: создание таблицы `products`,
добавление двух записей, последующее добавление поля `description NOT NULL`
через **вторую** миграцию.

## Структура

```
task_9_1/
├── alembic.ini
├── alembic/
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
│       ├── 0001_create_products.py     # первая миграция
│       └── 0002_add_description.py     # вторая миграция
├── database.py
├── models.py
├── main.py
└── requirements.txt
```

## Установка

```bash
pip install -r requirements.txt
```

## Воспроизведение шагов задания

### 1. Применить только первую миграцию (создаёт `products` без `description`)

```bash
alembic upgrade 0001_create_products
```

После этого таблица `products` существует с полями `id, title, price, count`.

### 2. Добавить две записи

```bash
# Запуск приложения
uvicorn main:app --reload
```

> ⚠️ В этот момент модель `Product` в `models.py` уже содержит поле
> `description`, но оно требуется (NOT NULL). Чтобы добавить записи **до**
> второй миграции, можно временно вставить их через сырой SQL:

```bash
sqlite3 products.db "INSERT INTO products (title, price, count) VALUES ('Apple', 0.5, 100);"
sqlite3 products.db "INSERT INTO products (title, price, count) VALUES ('Bread', 2.0, 30);"
```

Альтернативно — закомментировать поле `description` в `models.py`, добавить
записи через API, потом раскомментировать. Проверка:

```bash
sqlite3 products.db "SELECT * FROM products;"
```

### 3. Применить вторую миграцию

```bash
alembic upgrade head
```

Миграция `0002_add_description` добавит колонку `description NOT NULL`
с временным дефолтом `""` для существующих строк, затем снимет default.

### 4. Проверить

```bash
sqlite3 products.db "PRAGMA table_info(products);"
```

В выводе должно быть поле `description` (TEXT, NOT NULL).

## Откат

```bash
alembic downgrade -1   # откатить последнюю миграцию
alembic downgrade base # полностью обнулить
```

## Полезные команды Alembic

```bash
alembic current                # текущая версия
alembic history --verbose      # список миграций
alembic upgrade head           # применить все миграции
alembic revision --autogenerate -m "msg"   # сгенерировать новую (если меняем модель)
```

## Замечания

- `render_as_batch=True` в `env.py` обязателен для SQLite, поскольку
  он не поддерживает прямой `ALTER TABLE` для смены NOT NULL.
- Для PostgreSQL/MySQL `batch_alter_table` тоже работает корректно.
