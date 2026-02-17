from pydantic import (
    BeforeValidator,
    AfterValidator,
    Field,
)
from app.enums import IngredientUnitOfMeasure
from typing import Annotated, Optional
from ..validators import (
    float_validator,
    non_empty_str_validator,
    active_field_validator,
    name_validator,
)

from .base import ModelCreateSchema, ModelReadSchemaWithIDDates, ModelUpdateSchema

"""The pydantic models for ingredients"""


class IngredientCreate(ModelCreateSchema):
    name: Annotated[str, BeforeValidator(non_empty_str_validator)]
    active: Annotated[bool, BeforeValidator(active_field_validator)]
    purchasing_cost: Annotated[
        float, BeforeValidator(lambda x: float_validator(x, allow_negative=False))
    ]
    unit_amount: Annotated[
        float, BeforeValidator(lambda x: float_validator(x, allow_negative=False))
    ]
    unit_of_measure: IngredientUnitOfMeasure = Field()
    allergens: list[str] = Field()


class IngredientRead(ModelReadSchemaWithIDDates):
    name: str = Field()
    active: bool = Field()
    purchasing_cost: float = Field()
    unit_amount: float = Field()
    unit_of_measure: IngredientUnitOfMeasure = Field()
    allergens: list[str] = Field()


class IngredientUpdateSchema(ModelUpdateSchema):
    name: Optional[Annotated[str, AfterValidator(name_validator)]] = Field()
    active: Optional[Annotated[bool, BeforeValidator(active_field_validator)]] = Field()
    purchasing_cost: Optional[
        Annotated[
            float, BeforeValidator(lambda x: float_validator(x, allow_negative=False))
        ]
    ] = Field()
    unit_amount: Optional[
        Annotated[
            float, BeforeValidator(lambda x: float_validator(x, allow_negative=False))
        ]
    ]
    unit_of_measure: Optional[IngredientUnitOfMeasure] = Field()
    allergens: Optional[list[str]] = Field()
