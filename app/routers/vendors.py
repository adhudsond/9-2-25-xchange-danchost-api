"""Module containing vendors router."""

from typing import Annotated

from fastapi import APIRouter

from ..schemas.vendor import VendorCreateSchema, VendorReadSchema, VendorUpdateSchema
from ..services.vendors import vendors_service

vendors_router = APIRouter(prefix="/vendors", tags=["Vendors"])


@vendors_router.post("", status_code=201, response_model=VendorReadSchema)
async def create(create_data: Annotated[VendorCreateSchema, ...]) -> VendorReadSchema:
    return await vendors_service.create(create_data)


@vendors_router.get(
    "/by-name/{vendor_name}", status_code=200, response_model=VendorReadSchema
)
async def read_by_name(vendor_name: str) -> VendorReadSchema:
    return await vendors_service.read_by_name(vendor_name)


@vendors_router.get("/{vendor_id}", status_code=200, response_model=VendorReadSchema)
async def read(vendor_id: int) -> VendorReadSchema:
    return await vendors_service.read(vendor_id)


@vendors_router.put("/{vendor_id}", status_code=200, response_model=VendorReadSchema)
async def update(
    vendor_id: int, update_data: Annotated[VendorUpdateSchema, ...]
) -> VendorReadSchema:
    return await vendors_service.update(vendor_id, update_data)


__all__ = ["vendors_router"]
