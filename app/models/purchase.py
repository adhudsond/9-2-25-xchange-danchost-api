"""ORM Purchase model module."""
from datetime import datetime
from sqlalchemy import JSON, Integer, String, TIMESTAMP, Column, Table, ForeignKey
from sqlalchemy.orm import relationship
from .base import BaseORMModel, Mapped, mapped_column, Integer
from .promo_code import PromoCode

purchase_promo_code_association = Table(
    "purchase_promo_code_association",
    BaseORMModel.metadata,
    Column("purchase_id", ForeignKey("purchases.id"), primary_key=True),
    Column("promo_code_id", ForeignKey("promo_codes.id"), primary_key=True),
)

class Purchase(BaseORMModel):
    """Model representing a purchase."""

    __tablename__ = "purchases"

    customer_id: Mapped[int] = mapped_column(Integer(), nullable=False)
    promo_code: Mapped[list["PromoCode"]] = relationship(
        secondary=purchase_promo_code_association,
        lazy="immediate",
        uselist=True
    )
    purchase_date: Mapped[datetime] =  mapped_column(TIMESTAMP(True), default=datetime.now(), nullable=False)
    products: Mapped[list[dict]] = mapped_column(JSON(), nullable=False)
    payment_method: Mapped[str] = mapped_column(String(), nullable=False)
    
    
__all__ = ["Purchase"]