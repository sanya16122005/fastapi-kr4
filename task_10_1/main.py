"""
Задание 10.1
Кастомные исключения, обработчики и Pydantic-модели для ответов об ошибках.
"""
from typing import Optional

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI(title="KR4 - Task 10.1: Custom Exceptions")


# ---------- Pydantic-модели ответа об ошибке ----------
class ErrorDetail(BaseModel):
    code: str
    message: str
    extra: Optional[dict] = None


class ErrorResponse(BaseModel):
    error: ErrorDetail


# ---------- Кастомные исключения ----------
class CustomExceptionA(Exception):
    """Условие не выполнено."""

    status_code = status.HTTP_400_BAD_REQUEST
    code = "CONDITION_NOT_MET"

    def __init__(self, message: str = "Condition was not satisfied", extra=None):
        self.message = message
        self.extra = extra


class CustomExceptionB(Exception):
    """Ресурс не найден."""

    status_code = status.HTTP_404_NOT_FOUND
    code = "RESOURCE_NOT_FOUND"

    def __init__(self, resource: str, resource_id):
        self.message = f"{resource} with id={resource_id} not found"
        self.resource = resource
        self.resource_id = resource_id


# ---------- Обработчики ----------
@app.exception_handler(CustomExceptionA)
async def handle_exception_a(request: Request, exc: CustomExceptionA):
    print(f"[ERROR] CustomExceptionA at {request.url}: {exc.message}")
    return JSONResponse(
        status_code=exc.status_code,
        content=ErrorResponse(
            error=ErrorDetail(code=exc.code, message=exc.message, extra=exc.extra)
        ).model_dump(),
    )


@app.exception_handler(CustomExceptionB)
async def handle_exception_b(request: Request, exc: CustomExceptionB):
    print(f"[ERROR] CustomExceptionB at {request.url}: {exc.message}")
    return JSONResponse(
        status_code=exc.status_code,
        content=ErrorResponse(
            error=ErrorDetail(
                code=exc.code,
                message=exc.message,
                extra={"resource": exc.resource, "id": exc.resource_id},
            )
        ).model_dump(),
    )


# ---------- Эндпоинты, кидающие кастомные исключения ----------
fake_db = {1: {"id": 1, "title": "First"}}


@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id not in fake_db:
        raise CustomExceptionB(resource="Item", resource_id=item_id)
    return fake_db[item_id]


@app.post("/divide")
def divide(a: float, b: float):
    if b == 0:
        raise CustomExceptionA(
            message="Cannot divide by zero", extra={"a": a, "b": b}
        )
    return {"result": a / b}


@app.get("/")
def root():
    return {
        "endpoints": {
            "GET /items/{id}": "raises CustomExceptionB if id not in {1}",
            "POST /divide?a=10&b=0": "raises CustomExceptionA on b==0",
        }
    }
