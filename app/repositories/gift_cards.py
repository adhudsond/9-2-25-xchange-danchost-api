from app.models import GiftCard
from ..db import db_handler
from sqlalchemy import select

""""Gift cards repository"""


class GiftCardRepository:
    """The logic to talk to the gift cards database"""

    async def create(self, **attributes) -> GiftCard:
        """
        Create a new customer with lifetime_spent initialized to 0.0.
        """
        giftcard = GiftCard(**attributes)
        async with db_handler.get_async_session() as session:
            session.add(giftcard)
            await session.commit()
            await session.refresh(giftcard)
            return giftcard

    async def get_by_id(self, giftcard_id: int) -> GiftCard:
        """
        Retrieve a gift card by ID.
        """
        async with db_handler.get_async_session() as session:
            result = await session.execute(
                select(GiftCard).where(GiftCard.id == giftcard_id)
            )
            return result.scalar_one_or_none()

    async def get_by_code(self, giftcard_code: str) -> GiftCard:
        """
        Retrieve a gift card by code.
        """
        async with db_handler.get_async_session() as session:
            result = await session.execute(
                select(GiftCard).where(GiftCard.code == giftcard_code)
            )
            return result.scalar_one_or_none()

    async def update(
        self,
        giftcard_id: int,
        active: bool | None = None,
        code: str | None = None,
        purchase_date: str | None = None,
        initial_balance: float | None = None,
        remaining_balance: float | None = None,
    ) -> GiftCard:
        """
        Update a gift card by id.
        """
        async with db_handler.get_async_session() as session:
            giftcard = (
                await session.execute(
                    select(GiftCard).where(GiftCard.id == giftcard_id)
                )
            ).scalar_one()

            if active is not None:
                giftcard.active = active
            if code is not None:
                giftcard.code = code
            if purchase_date is not None:
                giftcard.initial_balance = purchase_date
            if initial_balance is not None:
                giftcard.initial_balance = initial_balance
            if remaining_balance is not None:
                giftcard.remaining_balance = remaining_balance

            await session.commit()
            await session.refresh(giftcard)
            return giftcard


gift_cards_repository = GiftCardRepository()
