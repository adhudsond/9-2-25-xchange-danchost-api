"""Module containing gift cards router."""

from fastapi import APIRouter
from app.schemas.gift_cards import GiftCardCreate, GiftCardRead, GiftCardUpdateSchema
from app.services.gift_cards import gift_cards_service
from typing import Annotated


gift_cards_router = APIRouter(prefix="/giftcards", tags=["giftcard"])


@gift_cards_router.post("", status_code=201, response_model=GiftCardRead)
async def create_gift_card(create_data: GiftCardCreate) -> GiftCardRead:
    giftcard = await gift_cards_service.create_gift_card(create_data)
    return giftcard


@gift_cards_router.get(
    "/code/{giftcard_code}", status_code=200, response_model=GiftCardRead
)
async def get_gift_card_by_code(giftcard_code: str) -> GiftCardRead:
    giftcard = await gift_cards_service.get_gift_card_by_code(giftcard_code)
    return giftcard


@gift_cards_router.get(
    "/id/{giftcard_id}", status_code=200, response_model=GiftCardRead
)
async def get_gift_card_by_id(giftcard_id: int) -> GiftCardRead:
    giftcard = await gift_cards_service.get_gift_card_by_id(giftcard_id)
    return giftcard


@gift_cards_router.put("/update/{giftcard_id}", response_model=GiftCardRead)
async def update_gift_card(
    giftcard_id: int, update_data: Annotated[GiftCardUpdateSchema, ...]
) -> GiftCardRead:
    return await gift_cards_service.update(giftcard_id, update_data)


__all__ = ["gift_cards_router"]
