from ..models.drink import Drink
from ..db import db_handler

"""Drinks repository"""


class DrinkRepository:
    """The logic to talk to the drinks database"""

    async def create(self, **create_props) -> Drink:
        async with db_handler.get_async_session() as session:
            drink = Drink(**create_props)
            session.add(drink)
            await session.commit()
            await session.refresh(drink)
            return drink


drinks_repository = DrinkRepository()
