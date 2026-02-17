"""Module containing all product data objects"""
from typing import Annotated
from pydantic import BeforeValidator, AfterValidator, model_validator

from .base import Field, ModelCreateSchema, ModelReadSchemaWithIDDates
from .vendor import VendorCreateSchema
from ..enums import ProductTypeEnum
from ..validators import non_empty_str_validator, positive_num_validator,  float_validator, name_validator

class ProductCreateSchema(ModelCreateSchema):    
    name: Annotated[str, AfterValidator(lambda x: name_validator(x, 100))] = Field()
    type: ProductTypeEnum = Field()
    active: bool = Field(default=True)
    purchasing_cost: Annotated[
        float, AfterValidator(lambda x: float_validator(x, allow_negative=False))
    ] = Field()
    vendor_id: Annotated[int | None, BeforeValidator(positive_num_validator)] = Field(default=None)
    vendor: Annotated[VendorCreateSchema | None, ...] = Field(default=None)
    purchasing_cost: Annotated[
        float, AfterValidator(lambda x: float_validator(x, allow_negative=False))
    ] = Field()
    allergen_list: list[str] = Field(default_factory=list)
    markup_percentage: Annotated[
        float, BeforeValidator(lambda x: float_validator(x, allow_negative=False))
    ] = Field()

    @model_validator(mode="after")
    def check_vendor_or_vendor_id(self) -> "ProductCreateSchema":
        """Ensure that either vendor_id or vendor is provided."""
        if not (self.vendor_id or self.vendor):
            raise ValueError("Either vendor_id or vendor must be provided.")
        if self.vendor_id and self.vendor:
            raise ValueError("Only one of vendor_id or vendor should be provided.")
        return self
    
class ProductReadSchema(ModelReadSchemaWithIDDates):
    name: str = Field()
    type: ProductTypeEnum = Field()
    active: bool = Field()
    purchasing_cost: float = Field()
    vendor_id: int = Field()
    purchasing_cost: float = Field()
    allergen_list: list[str] = Field(default_factory=list)
    markup_percentage: float = Field()
