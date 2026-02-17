from ..schemas.ingredients import (
    IngredientCreate,
    IngredientRead,
    IngredientUpdateSchema,
)
from ..repositories.ingredients import ingredients_repository

"""The gift ingredients service"""


class IngredientService:
    """Logic layer for managing ingredient objects"""

    async def create_ingredient(self, payload: IngredientCreate) -> IngredientRead:
        ingredient = await ingredients_repository.create(**payload.model_dump())
        return IngredientRead.model_validate(ingredient)

    async def update(
        self, ingredient_id: int, update_data: IngredientUpdateSchema
    ) -> IngredientRead:
        updated = await ingredients_repository.update(
            ingredient_id, **update_data.model_dump()
        )
        return IngredientRead.model_validate(updated)


ingredients_service = IngredientService()
