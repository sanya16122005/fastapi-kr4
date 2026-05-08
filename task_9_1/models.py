"""
Модель Product.

ВАЖНО: эта версия модели уже содержит поле `description` (NOT NULL),
которое добавляется во ВТОРОЙ миграции.
Для воспроизведения шагов задания см. README.md и комментарий ниже.
"""
from sqlalchemy import Column, Float, Integer, String

from database import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    count = Column(Integer, nullable=False, default=0)

    # Добавлено во второй миграции (см. alembic/versions/0002_*.py)
    description = Column(String, nullable=False)
