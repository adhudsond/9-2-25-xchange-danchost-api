"""ORM Vendor model module."""
from __future__ import annotations
from typing import TYPE_CHECKING
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import BaseORMModel

if TYPE_CHECKING:
    from .product import Product
class VendorAddress(BaseORMModel):
    """Model representing a vendor's address."""

    __tablename__ = "vendor_addresses"
    street: Mapped[str] = mapped_column(String(50), nullable=False)
    unit: Mapped[str | None] = mapped_column(String(20))
    city: Mapped[str] = mapped_column(String(20), nullable=False)
    state: Mapped[str] = mapped_column(String(20), nullable=False)
    zip: Mapped[str] = mapped_column(String(20), nullable=False)

    vendor_id: Mapped[int] = mapped_column(ForeignKey("vendors.id"), nullable=False)
    vendor: Mapped["Vendor"] = relationship(back_populates="addresses", single_parent=True)


class VendorContact(BaseORMModel):
    """Model representing a vendor's contact information."""

    __tablename__ = "vendor_contacts"
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    phone: Mapped[str | None] = mapped_column(String(14), nullable=True, default=None)
    email: Mapped[str |None] = mapped_column(String(50), nullable=True, default=None)
    title: Mapped[str] = mapped_column(String(50), nullable=False)
    vendor_id: Mapped[int] = mapped_column(ForeignKey("vendors.id"), nullable=False)
    vendor: Mapped["Vendor"] = relationship(back_populates="contacts", single_parent=True)


class Vendor(BaseORMModel):
    """Model representing a vendor."""

    __tablename__ = "vendors"
    name: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)

    addresses: Mapped[list[VendorAddress]] = relationship(
        back_populates="vendor", 
        uselist=True, 
        cascade="all, delete-orphan",
        lazy="immediate"
    )
    contacts: Mapped[list[VendorContact]] = relationship(
        back_populates="vendor",
        uselist=True,
        cascade="all, delete-orphan",
        lazy="immediate"
    )
    products: Mapped[list['Product'] ] = relationship( #type: ignore
        back_populates="vendor",
        uselist=True,
        cascade="all, delete-orphan",
        lazy="selectin"
    ) 

__all__ = ['VendorAddress','Vendor', 'VendorContact']
