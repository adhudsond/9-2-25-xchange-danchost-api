from sqlalchemy import String, REAL, Boolean, ForeignKey, UniqueConstraint
from sqlalchemy.orm import mapped_column, Mapped
from .base import BaseORMModel


class Customer(BaseORMModel):
    """The model structure for the customer table with validation-based schema"""

    __tablename__ = "customers"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, unique=True)
    active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    first_name: Mapped[str] = mapped_column(String(50), nullable=False)
    last_name: Mapped[str] = mapped_column(String(50), nullable=False)
    email: Mapped[str | None] = mapped_column(String(100), unique=True, nullable=True)
    phone_number: Mapped[str] = mapped_column(String(10), unique=True, nullable=False)
    lifetime_spent: Mapped[float] = mapped_column(
        REAL(precision=2), nullable=False, default=0.00
    )


__all__ = ["Customer"]
