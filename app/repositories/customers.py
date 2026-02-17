from ..models.customers import Customer
from ..db import db_handler
from sqlalchemy import select


class CustomersRepository:
    """Repository for interacting with Customer records in the database."""

    async def create(self, **create_data) -> Customer:
        """
        Create a new customer with lifetime_spent initialized to 0.0.
        """
        async with db_handler.get_async_session() as session:
            customer = Customer(**create_data)
            session.add(customer)
            await session.commit()
            await session.refresh(customer)
            return customer

    async def get_by_id(self, customer_id: int) -> Customer | None:
        """
        Retrieve a customer by ID.
        """
        async with db_handler.get_async_session() as session:
            result = await session.execute(
                select(Customer).where(Customer.id == customer_id)
            )
            return result.scalar_one_or_none()

    async def update(self, customer_id: int, **update_data) -> Customer | None:
        """
        Update an existing customer by ID.
        Only updates fields that are provided in update_data.
        """
        async with db_handler.get_async_session() as session:
            result = await session.execute(
                select(Customer).where(Customer.id == customer_id)
            )
            customer = result.scalar_one_or_none()

            if customer is None:
                return None

            for key, value in update_data.items():
                if hasattr(customer, key):
                    setattr(customer, key, value)

            await session.commit()
            await session.refresh(customer)
            return customer

    async def list_all(self) -> list[Customer]:
        """
        Retrieve all customers from the database.
        """
        async with db_handler.get_async_session() as session:
            result = await session.execute(select(Customer))
            return result.scalars().all()

    async def soft_delete(self, customer_id: int) -> Customer | None:
        """
        Soft delete a customer by setting active to False.
        """
        async with db_handler.get_async_session() as session:
            result = await session.execute(
                select(Customer).where(Customer.id == customer_id)
            )
            customer = result.scalar_one_or_none()

            if customer is None:
                return None

            customer.active = False
            await session.commit()
            await session.refresh(customer)
            return customer


customers_repository = CustomersRepository()
