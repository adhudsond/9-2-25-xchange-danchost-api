from ..services.promo_codes import promo_code_service
from ..schemas.promo_code import (
    PromoCodeCreate,
    PromoCodeRead,
    PromoCodeUpdate,
    PromoCodePatchStartDate,
    PromoCodePatchEndDate,
)

from fastapi import APIRouter

promo_code_router = APIRouter(prefix="/promocodes", tags=["PromoCodes"])


@promo_code_router.post("", status_code=201, response_model=PromoCodeRead)
async def create(create_body: PromoCodeCreate) -> PromoCodeRead:
    return await promo_code_service.create_promo_code(create_body)


@promo_code_router.put("/{promo_code_id}", response_model=PromoCodeRead)
async def update(promo_code_id: int, update_body: PromoCodeUpdate) -> PromoCodeRead:
    return await promo_code_service.update_promo_code(promo_code_id, update_body)


@promo_code_router.get(
    "/{promo_code_id}", status_code=200, response_model=PromoCodeRead | None
)
async def get_by_id(promo_code_id: int) -> PromoCodeRead | None:
    return await promo_code_service.get_promo_code_by_id(promo_code_id)


@promo_code_router.patch("/{promo_code_id}/start-date", response_model=PromoCodeRead)
async def patch_start_date(
    promo_code_id: int, patch_body: PromoCodePatchStartDate
) -> PromoCodeRead:
    return await promo_code_service.patch_promo_code_start_date(
        promo_code_id, patch_body
    )


@promo_code_router.patch("/{promo_code_id}/end-date", response_model=PromoCodeRead)
async def patch_end_date(
    promo_code_id: int, patch_body: PromoCodePatchEndDate
) -> PromoCodeRead:
    return await promo_code_service.patch_promo_code_end_date(promo_code_id, patch_body)


__all__ = ["promo_code_router"]
