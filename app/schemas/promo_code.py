from pydantic import Field, AfterValidator, BeforeValidator, model_validator
from typing_extensions import Annotated
from datetime import datetime
from ..enums import PromoCodeDiscountType
from .base import ModelCreateSchema, ModelReadSchemaWithIDDates, ModelUpdateSchema
from ..validators import (
    non_empty_str_validator,
    float_validator,
    date_validator,
    non_empty_list_validator,
    promo_name_validator,
    promo_desc_validator,
)
from ..utils.common import format_date

"""The Promo code schema"""


class PromoCodeCreate(ModelCreateSchema):
    name: Annotated[
        str,
        AfterValidator(non_empty_str_validator),
        AfterValidator(promo_name_validator),
    ] = Field()
    description: Annotated[
        str,
        AfterValidator(non_empty_str_validator),
        AfterValidator(promo_desc_validator),
    ] = Field()
    type: PromoCodeDiscountType = Field()
    amount: Annotated[
        float, AfterValidator(lambda v: float_validator(v, allow_negative=False))
    ] = Field()
    start_date: Annotated[
        datetime, BeforeValidator(lambda v: date_validator(v, allow_past=False))
    ] = Field()
    end_date: Annotated[
        datetime, BeforeValidator(lambda v: date_validator(v, allow_past=False))
    ] = Field()
    minimum_purchase_amount: Annotated[
        float, AfterValidator(lambda v: float_validator(v, allow_negative=False))
    ] = Field()
    customer_ids: Annotated[list[int], AfterValidator(non_empty_list_validator)] = (
        Field()
    )

    @model_validator(mode="after")
    def validate_amount(self):
        t = self.type
        amount = self.amount
        if t == PromoCodeDiscountType.PERCENTAGE:
            if amount != int(amount):
                raise ValueError("Amount must be a whole number when type is percent.")
        elif t == PromoCodeDiscountType.FLAT:
            if round(amount, 2) != amount:
                raise ValueError(
                    "Amount may have up to two decimals when type is flat."
                )

        return self

    @model_validator(mode="after")
    def check_dates(self):
        if self.end_date <= self.start_date:
            raise ValueError("end_date must be after start_date")
        return self


class PromoCodeUpdate(ModelUpdateSchema):
    name: Annotated[
        str | None,
        AfterValidator(non_empty_str_validator),
        AfterValidator(promo_name_validator),
    ] = Field(default=None)
    description: Annotated[
        str | None,
        AfterValidator(non_empty_str_validator),
        AfterValidator(promo_desc_validator),
    ] = Field(default=None)
    type: PromoCodeDiscountType | None = Field(default=None)
    amount: Annotated[
        float | None, AfterValidator(lambda v: float_validator(v, allow_negative=False))
    ] = Field(default=None)
    start_date: Annotated[
        datetime | None,
        BeforeValidator(lambda v: date_validator(v, allow_past=False)),
    ] = Field(default=None)
    end_date: Annotated[
        datetime | None,
        BeforeValidator(lambda v: date_validator(v, allow_past=False)),
    ] = Field(default=None)
    minimum_purchase_amount: Annotated[
        float | None, AfterValidator(lambda v: float_validator(v, allow_negative=False))
    ] = Field(default=None)
    customer_ids: Annotated[
        list[int] | None, AfterValidator(non_empty_list_validator)
    ] = Field(default=None)


class PromoCodeRead(ModelReadSchemaWithIDDates):
    name: str = Field()
    description: str = Field()
    type: PromoCodeDiscountType = Field()
    amount: Annotated[float, AfterValidator(lambda v: round(v, 2))] = Field()
    start_date: Annotated[
        str, BeforeValidator(lambda v: format_date(v, "%m/%d/%Y"))
    ] = Field()
    end_date: Annotated[str, BeforeValidator(lambda v: format_date(v, "%m/%d/%Y"))] = (
        Field()
    )
    minimum_purchase_amount: Annotated[float, AfterValidator(lambda v: round(v, 2))] = (
        Field()
    )
    customer_ids: Annotated[list[int], BeforeValidator(lambda v: [v.id for v in v])] = (
        Field(alias="customers", serialization_alias="customer_ids")
    )


class PromoCodePatchStartDate(ModelUpdateSchema):
    start_date: Annotated[
        datetime,
        BeforeValidator(lambda v: date_validator(v, allow_past=False)),
    ] = Field()

    @model_validator(mode="after")
    def validate_start_date_only(self):
        return self


class PromoCodePatchEndDate(ModelUpdateSchema):
    end_date: Annotated[
        datetime,
        BeforeValidator(lambda v: date_validator(v, allow_past=False)),
    ] = Field()

    @model_validator(mode="after")
    def validate_end_date_only(self):
        return self


__all__ = [
    "PromoCodeCreate",
    "PromoCodeRead",
    "PromoCodeUpdate",
    "PromoCodePatchStartDate",
    "PromoCodePatchEndDate",
]
