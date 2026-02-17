"""Module containing all purchase data objects"""

from datetime import datetime
from typing import Annotated
from pydantic import AfterValidator, BeforeValidator, computed_field

from app.validators import non_empty_list_validator

from .base import BaseModel, Field, ModelCreateSchema, ModelReadSchemaWithID

class ProductListItemView(BaseModel):
    id: int =  Field()
    amount: Annotated[float, ...] = Field()

class PurchaseCreateSchema(ModelCreateSchema):
    customer_id: int = Field()
    promo_code: Annotated[list[int], AfterValidator(non_empty_list_validator)] = (
        Field()
    )
    products: Annotated[list[ProductListItemView], ...] =  Field()
    payment_method: Annotated[str, ...] = Field()
    
class PurchaseReadSchema(ModelReadSchemaWithID):
    customer_id: int = Field()
    promo_code:Annotated[list[int], BeforeValidator(lambda v: [v.id for v in v])] = (
    Field(alias="promo_code", serialization_alias="promo_code_id")
    )
    products: list[ProductListItemView] = Field()
    payment_method: str = Field()
    purchase_date: Annotated[datetime, ...] = Field()
    
    @computed_field
    @property
    def purchase_total(self) -> float:
        return round(sum([p.amount for p in self.products]), 2)
    
class PurchaseUpdateSchema(ModelCreateSchema):
    promo_code_id: int = Field()
    products: Annotated[list[ProductListItemView], ...] =  Field()
    payment_method: Annotated[str, ...] = Field()