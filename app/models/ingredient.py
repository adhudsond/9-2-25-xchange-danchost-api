from sqlalchemy import CheckConstraint, String, Boolean, REAL, JSON
from .base import BaseORMModel, mapped_column, Mapped
from app.enums import IngredientUnitOfMeasure


class Ingredient(BaseORMModel):
    """creates table for ingredients."""

    __tablename__ = "ingredients"

    active: Mapped[bool] = mapped_column(Boolean(), nullable=False)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    purchasing_cost: Mapped[float] = mapped_column(REAL(precision=2), nullable=False)
    unit_amount: Mapped[float] = mapped_column(REAL(precision=2), nullable=False)
    unit_of_measure: Mapped[IngredientUnitOfMeasure] = mapped_column(
        String(), nullable=False
    )
    allergens: Mapped[list[str]] = mapped_column(JSON, nullable=False)

    __table_args__ = (
        CheckConstraint(
            unit_of_measure.in_([e.value for e in IngredientUnitOfMeasure]),
            name="check_unit_of_measure_valid",
        ),
    )


__all__ = ["Ingredient"]
