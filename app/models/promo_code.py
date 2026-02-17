from sqlalchemy import REAL, CheckConstraint, String, Column, Table, ForeignKey, Date
from sqlalchemy.orm import mapped_column, Mapped, relationship
from .customers import Customer
from datetime import date
from .base import BaseORMModel
from ..enums import PromoCodeDiscountType

promo_code_customer_association = Table(
    "promo_code_customer_association",
    BaseORMModel.metadata,
    Column("promo_code_id", ForeignKey("promo_codes.id"), primary_key=True),
    Column("customer_id", ForeignKey("customers.id"), primary_key=True),
)

class PromoCode(BaseORMModel):
    """Model structure for promocodes table"""

    __tablename__ = "promo_codes"

    name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    description: Mapped[str] = mapped_column(String(100), nullable=False)
    type: Mapped[PromoCodeDiscountType] = mapped_column(String(20), nullable=False)
    amount: Mapped[float] = mapped_column(REAL, nullable=False)
    start_date: Mapped[date] = mapped_column(Date, nullable=False)
    end_date: Mapped[date] = mapped_column(Date, nullable=False)
    minimum_purchase_amount: Mapped[float] = mapped_column(REAL, nullable=False)
    customers: Mapped[list["Customer"]] = relationship(
        secondary=promo_code_customer_association, 
        lazy="immediate",
        uselist=True
    )
    
    __table_args__ = (
        CheckConstraint(
            type.in_([e.value for e in PromoCodeDiscountType]),
            name="check_promo_code_type_valid",
        ),
    )


__all__ = ["PromoCode"]
