"""Products repository/data module."""

from ..db import db_handler
from ..models.product import Product


class ProductsRepository:
    """Data layer for Product ORM objects."""
    async def create(self, **create_args:dict) -> Product:
        async with db_handler.get_async_session() as session:
            product = Product(**create_args)
            session.add(product)
            await session.commit()
            await session.refresh(product)
            return product


products_repository = ProductsRepository()

__all__ = ['ProductsRepository']
