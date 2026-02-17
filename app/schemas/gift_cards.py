from pydantic import Field, BeforeValidator, AfterValidator, BaseModel, Field
from typing_extensions import Annotated, Optional
from ..utils.common import format_date
from ..validators import (
    mmddyyyy_format_validator,
    active_field_validator,
    float_validator,
    giftcard_code_validator,
)
from ..schemas.base import ModelReadSchemaWithIDDates, ModelUpdateSchema

"""The pydantic models for gift cards"""


class GiftCardCreate(BaseModel):
    active: Annotated[bool, BeforeValidator(active_field_validator)]
    purchase_date: Annotated[str, BeforeValidator(mmddyyyy_format_validator)]
    initial_balance: Annotated[
        float, BeforeValidator(lambda x: float_validator(x, allow_negative=False))
    ]
    remaining_balance: Annotated[
        float, BeforeValidator(lambda x: float_validator(x, allow_negative=False))
    ]


class GiftCardRead(ModelReadSchemaWithIDDates):
    code: str = Field()
    active: bool = Field()
    purchase_date: Annotated[str, (lambda v: format_date(v, "%m/%d/%Y"))] = Field()
    initial_balance: float = Field()
    remaining_balance: float = Field()


class GiftCardUpdateSchema(ModelUpdateSchema):
    code: Optional[Annotated[str, AfterValidator(giftcard_code_validator)]] = Field()
    active: Optional[Annotated[bool, BeforeValidator(active_field_validator)]] = Field()
    purchase_date: Optional[
        Annotated[str, AfterValidator(mmddyyyy_format_validator)]
    ] = Field()
    initial_balance: Optional[
        Annotated[
            float, BeforeValidator(lambda x: float_validator(x, allow_negative=False))
        ]
    ] = Field()
    remaining_balance: Optional[
        Annotated[
            float, BeforeValidator(lambda x: float_validator(x, allow_negative=False))
        ]
    ]
