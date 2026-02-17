"""Module containing products router."""
from typing import Annotated

from fastapi import APIRouter

from ..schemas.product import ProductCreateSchema, ProductReadSchema
from ..services.products import products_service

products_router =  APIRouter(prefix="/products", tags=['Products'])

@products_router.post("", status_code=201, response_model=ProductReadSchema)
async def create(create_data: Annotated[ProductCreateSchema, ...]) -> ProductReadSchema:
    return await products_service.create(create_data)

__all__ = ['products_router']
