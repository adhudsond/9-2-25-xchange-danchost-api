"""Purchases service module."""

from ..repositories.purchases import purchases_repository
from ..schemas.purchase import PurchaseCreateSchema, PurchaseReadSchema
from ..models.promo_code import PromoCode, PromoCodeDiscountType

def apply_promo_codes(
    base_total: float,
    promo_codes: list[PromoCode],
) -> tuple[float, list[dict]]:
        """
        Returns:
        - final_total
        - breakdown of discounts applied
        """
        total = base_total
        discounts_applied = []

        for promo in promo_codes:
            if total < promo.minimum_purchase_amount:
                continue

            if promo.type == PromoCodeDiscountType.PERCENTAGE:
                discount = round(total * (promo.amount / 100), 2)

            elif promo.type == PromoCodeDiscountType.FLAT:
                discount = round(min(promo.amount, total), 2)

            else:
                continue

            total = round(total - discount, 2)

            discounts_applied.append({
                "promo_code_id": promo.id,
                "discount": discount,
                "remaining_total": total,
            })
        return total, discounts_applied

class PurchasesService:
    """Logic layer for managing Purchase objects"""

    async def create(self, create_obj: PurchaseCreateSchema) -> PurchaseReadSchema:
        
        created = await purchases_repository.create(**create_obj.model_dump())
        return PurchaseReadSchema.model_validate(created)

    async def update(
        self, obj_id: int, update_obj: PurchaseCreateSchema
    ) -> PurchaseReadSchema:
        updated = await purchases_repository.update(obj_id, **update_obj.model_dump())
        return PurchaseReadSchema.model_validate(updated)

    async def get_by_id(self, obj_id: int) -> PurchaseReadSchema:
        purchase = await purchases_repository.get_by_id(obj_id)
        if not purchase:
            raise ValueError(f"Purchase with id {obj_id} not found")
        return PurchaseReadSchema.model_validate(purchase)


purchases_service = PurchasesService()
