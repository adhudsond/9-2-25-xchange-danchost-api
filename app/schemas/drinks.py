from ..schemas.base import ModelCreateSchema
"""The pydantic models for drinks"""
class CreateIngredient(ModelCreateSchema):
    name: str
    amount: int
    unit: float


class ReadIngredient(CreateIngredient):
    ...


class DrinkCreate(ModelCreateSchema):
    active: bool = True
    description: str
    list_of_ingredients: list[dict]
    name: str
    type: str
    production_cost: float
    markup_percentage: float


class DrinkRead(DrinkCreate):
    model_config = {"from_attributes":True}
    id: int


__all__ = ["DrinkCreate", "DrinkRead"]
