from ..models.ingredient import Ingredient
from ..db import db_handler
from sqlalchemy import select

"""Ingredients repository"""


class IngredientsRepository:
    """The logic to talk to the ingredients database"""

    async def create(self, **attributes) -> Ingredient:
        ingredient = Ingredient(**attributes)
        async with db_handler.get_async_session() as session:
            session.add(ingredient)
            await session.commit()
            await session.refresh(ingredient)
            return ingredient

    async def update(
        self,
        ingredient_id: int,
        active: bool | None = None,
        name: str | None = None,
        purchasing_cost: float | None = None,
        unit_amount: float | None = None,
        unit_of_measure: str | None = None,
        allergens: list[str] | None = None,
    ) -> Ingredient:
        async with db_handler.get_async_session() as session:
            ingredient = (
                await session.execute(
                    select(Ingredient).where(Ingredient.id == ingredient_id)
                )
            ).scalar_one()

            if active is not None:
                ingredient.active = active
            if name is not None:
                ingredient.name = name
            if purchasing_cost is not None:
                ingredient.purchasing_cost = purchasing_cost
            if unit_amount is not None:
                ingredient.unit_amount = unit_amount
            if unit_of_measure is not None:
                ingredient.unit_of_measure = unit_of_measure
            if allergens is not None:
                ingredient.allergens = allergens

            await session.commit()
            await session.refresh(ingredient)
            return ingredient


ingredients_repository = IngredientsRepository()
