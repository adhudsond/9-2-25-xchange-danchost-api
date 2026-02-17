from ..repositories.customers import customers_repository
from ..schemas.customers import CustomerCreate, CustomerRead, CustomerUpdate
from typing import List


"""The customers service"""


class CustomersService:
    async def create_customer(self, create_data: CustomerCreate) -> CustomerRead:
        """The logic structure for customers"""
        customer = await customers_repository.create(**create_data.model_dump())
        return CustomerRead.model_validate(customer)

    async def update_customer(
        self, customer_id: int, update_data: CustomerUpdate
    ) -> CustomerRead | None:
        """
        Update an existing customer with provided fields.
        Only non-None fields will be updated.
        """

        update_dict = update_data.model_dump(exclude_unset=True)

        customer = await customers_repository.update(customer_id, **update_dict)

        if customer is None:
            return None

        return CustomerRead.model_validate(customer)

    async def delete_customer(self, customer_id: int) -> CustomerRead | None:
        """
        Soft delete a customer by marking them as inactive.
        """
        customer = await customers_repository.soft_delete(customer_id)

        if customer is None:
            return None

        return CustomerRead.model_validate(customer)


customers_service = CustomersService()
