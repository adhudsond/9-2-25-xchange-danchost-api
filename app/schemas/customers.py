from typing import Annotated, Self
from decimal import Decimal
from pydantic import AfterValidator, field_validator, model_validator
from .base import (
    Field,
    ModelCreateSchema,
    ModelReadSchema,
    ModelReadSchemaWithIDDates,
    ModelUpdateSchema,
)

from ..validators import (
    email_validator,
    name_validator,
    phone_number_validator,
    non_empty_str_validator,
)


class CustomerCreate(ModelCreateSchema):
    active: bool = Field()
    first_name: Annotated[str, AfterValidator(name_validator)] = Field(max_length=50)
    last_name: Annotated[str, AfterValidator(name_validator)] = Field(max_length=50)
    email: Annotated[str | None, AfterValidator(email_validator)] = Field(default=None)
    phone_number: Annotated[str, AfterValidator(phone_number_validator)] = Field()
    lifetime_spent: Decimal = Field(
        default=Decimal("0.00"), max_digits=12, decimal_places=2
    )

    @field_validator("lifetime_spent", mode="before")
    @classmethod
    def set_lifetime_spent_to_zero(cls, v):
        """Ensure lifetime_spent is set to zero on creation"""
        return Decimal("0.00")

    @model_validator(mode="after")
    def validate(self) -> Self:
        return self


class CustomerRead(ModelReadSchemaWithIDDates):
    model_config = {"from_attributes": True}
    id: int = Field()
    active: bool = Field()
    first_name: str = Field()
    last_name: str = Field()
    email: str | None = Field(default=None)
    phone_number: str = Field()
    lifetime_spent: Decimal = Field()


class CustomerUpdate(ModelUpdateSchema):
    active: bool | None = Field(default=None)
    first_name: Annotated[str | None, AfterValidator(name_validator)] = Field(
        default=None, max_length=50
    )
    last_name: Annotated[str | None, AfterValidator(name_validator)] = Field(
        default=None, max_length=50
    )
    email: Annotated[str | None, AfterValidator(email_validator)] = Field(default=None)
    phone_number: Annotated[str | None, AfterValidator(phone_number_validator)] = Field(
        default=None
    )


__all__ = ["CustomerCreate", "CustomerRead", "CustomerUpdate"]
