from sqlalchemy import JSON, Boolean, Float, String
from sqlalchemy.orm import Mapped, mapped_column

from .base import BaseORMModel


class Drink(BaseORMModel):
    """ The model structure for drinks table """
    __tablename__ = "drinks"
    active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    description: Mapped[str] = mapped_column(String(50))
    list_of_ingredients: Mapped[list[dict]] = mapped_column(JSON, default=list)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    type: Mapped[str] = mapped_column(String(50), nullable=False)
    production_cost: Mapped[float] = mapped_column(Float, nullable=False)
    markup_percentage: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)


__all__ = ["Drink"]
