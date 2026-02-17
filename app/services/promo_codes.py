from ..repositories.promo_codes import promo_code_repository
from ..schemas.promo_code import PromoCodeCreate, PromoCodeRead, PromoCodeUpdate
from ..schemas.promo_code import (
    PromoCodeCreate,
    PromoCodeRead,
    PromoCodePatchEndDate,
    PromoCodePatchStartDate,
)
from fastapi import HTTPException

"""The promocode service"""


class PromoCodeService:
    async def create_promo_code(self, create_data: PromoCodeCreate) -> PromoCodeRead:
        """The logic structure for promocode"""
        promo_code = await promo_code_repository.create(**create_data.model_dump())
        return PromoCodeRead.model_validate(promo_code)

    async def update_promo_code(
        self, promo_code_id: int, update_data: PromoCodeUpdate
    ) -> PromoCodeRead:
        """Update a promo code by its ID"""
        promo_code = await promo_code_repository.update(
            promo_code_id, **update_data.model_dump(exclude_unset=True)
        )
        return PromoCodeRead.model_validate(promo_code)

    async def get_promo_code_by_id(self, promo_code_id: int) -> PromoCodeRead | None:
        """Get a promo code by its ID"""
        promo_code = await promo_code_repository.get_by_id(promo_code_id)
        if promo_code:
            return PromoCodeRead.model_validate(promo_code)
        if not promo_code:
            raise HTTPException(status_code=404, detail="Promo code not found")

    async def patch_promo_code_start_date(
        self, promo_code_id: int, patch_data: PromoCodePatchStartDate
    ) -> PromoCodeRead:
        """Update only the start date of a promo code"""
        existing_promo = await promo_code_repository.get_by_id(promo_code_id)
        if not existing_promo:
            raise HTTPException(status_code=404, detail="Promo code not found")

        if patch_data.start_date.date() >= existing_promo.end_date:
            raise HTTPException(
                status_code=400, detail="start_date must be before end_date"
            )

        promo_code = await promo_code_repository.update(
            promo_code_id, **patch_data.model_dump(exclude_unset=True)
        )
        return PromoCodeRead.model_validate(promo_code)

    async def patch_promo_code_end_date(
        self, promo_code_id: int, patch_data: PromoCodePatchEndDate
    ) -> PromoCodeRead:
        """Update only the end date of a promo code"""
        existing_promo = await promo_code_repository.get_by_id(promo_code_id)
        if not existing_promo:
            raise HTTPException(status_code=404, detail="Promo code not found")

        if patch_data.end_date.date() <= existing_promo.start_date:
            raise HTTPException(
                status_code=400, detail="end_date must be after start_date"
            )

        promo_code = await promo_code_repository.update(
            promo_code_id, **patch_data.model_dump(exclude_unset=True)
        )
        return PromoCodeRead.model_validate(promo_code)


promo_code_service = PromoCodeService()
