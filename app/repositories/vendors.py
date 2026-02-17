"""Vendors repository/data module."""

from ..db import db_handler
from ..models.vendor import Vendor, VendorAddress, VendorContact
from sqlalchemy import select
from sqlalchemy.orm import selectinload


class VendorsRepository:
    """Data layer for Vendor ORM objects."""

    async def create(
        self, name: str, addresses: list[dict], contacts: list[dict]
    ) -> Vendor:
        async with db_handler.get_async_session() as session:
            existing_vendor = (
                await session.execute(select(Vendor).where(Vendor.name == name))
            ).scalar_one_or_none()

            if existing_vendor:
                return existing_vendor
            vendor = Vendor(
                name=name,
                addresses=[VendorAddress(**addr) for addr in addresses],
                contacts=[VendorContact(**con) for con in contacts],
            )
            session.add(vendor)
            await session.commit()
            await session.refresh(vendor)
            return vendor

    async def read(self, vendor_id: int) -> Vendor | None:
        async with db_handler.get_async_session() as session:
            result = (
                await session.execute(
                    select(Vendor)
                    .options(
                        selectinload(Vendor.addresses), selectinload(Vendor.contacts)
                    )
                    .where(Vendor.id == vendor_id)
                )
            ).scalar_one_or_none()
            return result

    async def read_by_name(self, name: str) -> Vendor | None:
        async with db_handler.get_async_session() as session:
            result = (
                await session.execute(
                    select(Vendor)
                    .options(
                        selectinload(Vendor.addresses), selectinload(Vendor.contacts)
                    )
                    .where(Vendor.name == name)
                )
            ).scalar_one_or_none()
            return result

    async def update(
        self,
        vendor_id: int,
        name: str | None = None,
        addresses: list[dict] | None = None,
        contacts: list[dict] | None = None,
    ) -> Vendor:
        async with db_handler.get_async_session() as session:
            vendor = (
                await session.execute(
                    select(Vendor)
                    .where(Vendor.id == vendor_id)
                    .options(
                        selectinload(Vendor.addresses), selectinload(Vendor.contacts)
                    )
                )
            ).scalar_one()

            if name is not None:
                vendor.name = name

            if addresses is not None:
                vendor.addresses = [VendorAddress(**addr) for addr in addresses]

            if contacts is not None:
                vendor.contacts = [VendorContact(**con) for con in contacts]

            await session.commit()
            await session.refresh(vendor)
            return vendor


vendors_repository = VendorsRepository()

__all__ = ["VendorsRepository"]
