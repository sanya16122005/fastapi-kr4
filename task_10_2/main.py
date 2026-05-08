"""
Задание 10.2
Валидация данных запроса через Pydantic + кастомный обработчик
RequestValidationError для информативных ответов.
"""
from typing import Optional

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, EmailStr, Field, conint, constr

app = FastAPI(title="KR4 - Task 10.2: Validation")


class User(BaseModel):
    username: str
    age: conint(gt=18)
    email: EmailStr
    password: constr(min_length=8, max_length=16)
    phone: Optional[str] = "Unknown"


class ValidationErrorItem(BaseModel):
    field: str
    message: str
    type: str


class ValidationErrorResponse(BaseModel):
    error: str = "validation_failed"
    detail: list[ValidationErrorItem]


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request, exc: RequestValidationError
):
    items: list[ValidationErrorItem] = []
    for err in exc.errors():
        # err["loc"] выглядит как ('body', 'age') — пропускаем 'body'
        loc = ".".join(str(x) for x in err["loc"] if x != "body")
        items.append(
            ValidationErrorItem(
                field=loc or "<root>",
                message=err["msg"],
                type=err["type"],
            )
        )
    print(f"[VALIDATION] {request.url}: {len(items)} error(s)")
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content=ValidationErrorResponse(detail=items).model_dump(),
    )


@app.post("/users", status_code=status.HTTP_201_CREATED)
def create_user(user: User):
    return {"message": "User accepted", "user": user.model_dump()}


@app.get("/")
def root():
    return {
        "hint": "POST /users with JSON {username, age>18, email, password 8..16, phone?}",
    }
