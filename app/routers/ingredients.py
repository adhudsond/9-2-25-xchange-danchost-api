"""Module containing ingredients router."""

from fastapi import APIRouter
from app.schemas.ingredients import IngredientCreate, IngredientRead
from app.services.ingredients import ingredients_service
from typing import Annotated
from ..schemas.ingredients import (
    IngredientRead,
    IngredientUpdateSchema,
)

ingredients_router = APIRouter(prefix="/ingredients", tags=["ingredient"])


@ingredients_router.post("", status_code=201, response_model=IngredientRead)
async def create_ingredient(create_data: IngredientCreate) -> IngredientRead:
    ingredient = await ingredients_service.create_ingredient(create_data)
    return ingredient


@ingredients_router.put("/{ingredient_id}", response_model=IngredientRead)
async def update(
    ingredient_id: int, update_data: Annotated[IngredientUpdateSchema, ...]
) -> IngredientRead:
    return await ingredients_service.update(ingredient_id, update_data)


__all__ = ["ingredients_router"]
