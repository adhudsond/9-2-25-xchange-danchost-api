from ..schemas.gift_cards import GiftCardCreate, GiftCardRead, GiftCardUpdateSchema
from ..repositories.gift_cards import gift_cards_repository
import secrets
import string
from fastapi import HTTPException


import logging


"""The gift cards service"""


logger = logging.getLogger(__name__)


def generate_giftcard_code() -> str:
    """Generate code in format DDDD-DDDD-DDDD-DDDD where D is alphanumeric."""
    chars = string.ascii_letters + string.digits
    groups = []
    for _ in range(4):
        group = "".join(secrets.choice(chars) for _ in range(4))
        groups.append(group)
    return "-".join(groups)


class GiftCardService:
    """Logic layer for managing gift card objects"""

    async def create_gift_card(self, payload: GiftCardCreate) -> GiftCardRead:
        data = payload.model_dump()
        if not data.get("code"):
            data["code"] = generate_giftcard_code()
        if data.get("remaining_balance", 0) <= 0:
            data["active"] = False
        giftcard = await gift_cards_repository.create(**data)
        return GiftCardRead.model_validate(giftcard)

    async def get_gift_card_by_id(self, gift_cards_repository_id: int) -> GiftCardRead:
        try:
            giftcard = await gift_cards_repository.get_by_id(gift_cards_repository_id)
            if giftcard is None:
                raise HTTPException(status_code=404, detail="Gift card not found")
            return GiftCardRead.model_validate(giftcard)
        except Exception:
            logger.exception("Gift card with id %s not found", gift_cards_repository_id)
            raise

    async def get_gift_card_by_code(
        self, gift_cards_repository_code: str
    ) -> GiftCardRead:
        giftcard = await gift_cards_repository.get_by_code(gift_cards_repository_code)
        if gift_cards_repository is None:
            raise HTTPException(status_code=404, detail="Gift card code not found")
        return GiftCardRead.model_validate(giftcard)

    async def update(
        self, ingredient_id: int, update_data: GiftCardUpdateSchema
    ) -> GiftCardRead:
        updated = await gift_cards_repository.update(
            ingredient_id, **update_data.model_dump()
        )
        return GiftCardRead.model_validate(updated)


gift_cards_service = GiftCardService()
