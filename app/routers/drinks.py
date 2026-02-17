from ..services.drinks import drinks_service
from ..schemas.drinks import DrinkCreate, DrinkRead
from fastapi import APIRouter, status

drink_router = APIRouter(prefix="/drinks", tags=["Drinks"])


@drink_router.post("", response_model=DrinkRead, status_code=status.HTTP_201_CREATED)
async def create_drinks(create_body: DrinkCreate) -> DrinkRead:
    return await drinks_service.create_drink(create_body)


__all__ = ["drink_router"]
