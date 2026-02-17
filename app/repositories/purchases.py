"""Purchases repository/data module."""

from ..db import db_handler
from ..models.purchase import Purchase
from ..models.promo_code import PromoCode
from sqlalchemy import select
from ..exceptions import NotFoundError


class PurchasesRepository:
    """Data layer for Purchase ORM objects."""

    async def create(self, **create_args: dict) -> Purchase:
        promo_code_ids =  create_args.pop("promo_code", None)
        async with db_handler.get_async_session() as session:
            promo_codes = []
            for pid in promo_code_ids:
                result = await session.execute(select(PromoCode).where(PromoCode.id == pid))
                promo = result.scalar_one_or_none()
                if not promo:
                    raise NotFoundError(f"PromoCode with id {pid}")
                promo_codes.append(promo)
            purchase = Purchase(**create_args, promo_code=promo_codes)

            session.add(purchase)
            await session.commit()
            await session.refresh(purchase)
            return purchase

    async def update(self, obj_id: int, **update_args: dict) -> Purchase:
        async with db_handler.get_async_session() as session:
            purchase = await session.get(Purchase, obj_id)
            for key, value in update_args.items():
                setattr(purchase, key, value)
            await session.commit()
            await session.refresh(purchase)
            return purchase

    async def get_by_id(self, obj_id: int) -> Purchase | None:
        async with db_handler.get_async_session() as session:
            purchase = await session.get(Purchase, obj_id)
            return purchase


purchases_repository = PurchasesRepository()

__all__ = ["PurchasesRepository"]
