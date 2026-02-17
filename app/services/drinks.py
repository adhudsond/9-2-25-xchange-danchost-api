from ..repositories.drinks import drinks_repository
from ..schemas.drinks import DrinkCreate, DrinkRead

"""The drinks service"""
class DrinkService:
    async def create_drink(self, create_data: DrinkCreate) -> DrinkRead:
        """The logic structure for drinks"""
        drink = await drinks_repository.create(**create_data.model_dump())
        return DrinkRead.model_validate(drink)


drinks_service = DrinkService()
