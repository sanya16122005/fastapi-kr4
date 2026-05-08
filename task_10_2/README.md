# Задание 10.2 — Валидация данных запроса

`POST /users` принимает JSON с пользователем. Валидация — через Pydantic
(`conint`, `constr`, `EmailStr`). Ошибки валидации перехватываются
кастомным обработчиком `RequestValidationError` и возвращаются в едином
формате `ValidationErrorResponse`.

## Запуск

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

> `pydantic[email]` нужен для `EmailStr` (зависит от `email-validator`).

## Тестирование

### Валидные данные

```bash
curl -X POST http://localhost:8000/users \
  -H "Content-Type: application/json" \
  -d '{"username":"alice","age":25,"email":"a@b.com","password":"qwerty12"}'
```
→ `201 Created`

### Возраст ≤ 18

```bash
curl -i -X POST http://localhost:8000/users \
  -H "Content-Type: application/json" \
  -d '{"username":"k","age":16,"email":"a@b.com","password":"qwerty12"}'
```
→ `422` с понятным `detail`

### Битый email + короткий пароль

```bash
curl -i -X POST http://localhost:8000/users \
  -H "Content-Type: application/json" \
  -d '{"username":"k","age":30,"email":"not-an-email","password":"123"}'
```
→ `422`, обе ошибки в `detail`

## Формат ответа на ошибки

```json
{
  "error": "validation_failed",
  "detail": [
    {"field": "age", "message": "Input should be greater than 18", "type": "..."},
    {"field": "email", "message": "value is not a valid email address", "type": "..."}
  ]
}
```
