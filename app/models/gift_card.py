from sqlalchemy import REAL, String, Boolean
from .base import BaseORMModel, mapped_column, Mapped


class GiftCard(BaseORMModel):
    """creates table for gift cards."""

    __tablename__ = "gift_cards"

    active: Mapped[bool] = mapped_column(Boolean(), nullable=False)
    code: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    purchase_date: Mapped[str] = mapped_column(String(50), nullable=False)
    initial_balance: Mapped[float] = mapped_column(REAL(precision=2), nullable=False)
    remaining_balance: Mapped[float] = mapped_column(REAL(precision=2), nullable=False)


__all__ = ["GiftCard"]
