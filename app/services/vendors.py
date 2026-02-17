"""Vendors service module."""

from fastapi import HTTPException
from ..repositories.vendors import vendors_repository
from ..schemas.vendor import VendorCreateSchema, VendorReadSchema, VendorUpdateSchema


class VendorsService:
    """Logic layer for managing Vendor objects"""

    async def create(self, create_obj: VendorCreateSchema) -> VendorReadSchema:
        created = await vendors_repository.create(**create_obj.model_dump())
        return VendorReadSchema.model_validate(created)

    async def read(self, vendor_id: int) -> VendorReadSchema:
        vendor = await vendors_repository.read(vendor_id)
        if vendor is None:
            raise HTTPException(status_code=404, detail="Vendor not found")
        return VendorReadSchema.model_validate(vendor)

    async def read_by_name(self, name: str) -> VendorReadSchema:
        vendor = await vendors_repository.read_by_name(name)
        if vendor is None:
            raise HTTPException(
                status_code=404, detail=f"Vendor with name '{name}' not found"
            )
        return VendorReadSchema.model_validate(vendor)

    async def update(
        self, vendor_id: int, update_obj: VendorUpdateSchema
    ) -> VendorReadSchema:
        updated = await vendors_repository.update(vendor_id, **update_obj.model_dump())
        return VendorReadSchema.model_validate(updated)


vendors_service = VendorsService()
