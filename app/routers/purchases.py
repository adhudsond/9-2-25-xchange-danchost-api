"""Module containing purchases router."""

from typing import Annotated

from fastapi import APIRouter

from ..schemas.purchase import (
    PurchaseCreateSchema,
    PurchaseReadSchema,
    PurchaseUpdateSchema,
)
from ..services.purchases import purchases_service

purchases_router = APIRouter(prefix="/purchases", tags=["Purchases"])


@purchases_router.post("", status_code=201, response_model=PurchaseReadSchema)
async def create(
    create_data: Annotated[PurchaseCreateSchema, ...],
) -> PurchaseReadSchema:
    return await purchases_service.create(create_data)


@purchases_router.put("/{obj_id}", status_code=200, response_model=PurchaseReadSchema)
async def update(
    obj_id: int, update_data: Annotated[PurchaseUpdateSchema, ...]
) -> PurchaseReadSchema:
    return await purchases_service.update(obj_id, update_data)


@purchases_router.get("/{obj_id}", status_code=200, response_model=PurchaseReadSchema)
async def get_by_id(obj_id: int) -> PurchaseReadSchema:
    return await purchases_service.get_by_id(obj_id)


__all__ = ["purchases_router"]
