from ..services.customers import customers_service
from ..schemas.customers import CustomerCreate, CustomerRead, CustomerUpdate
from fastapi import APIRouter, status, HTTPException
from typing import List

customer_router = APIRouter(prefix="/customers", tags=["Customers"])


@customer_router.post(
    "", response_model=CustomerRead, status_code=status.HTTP_201_CREATED
)
async def create_customer(create_body: CustomerCreate) -> CustomerRead:
    return await customers_service.create_customer(create_body)


@customer_router.get("", response_model=list[CustomerRead])
async def list_customers() -> list[CustomerRead]:
    return await customers_service.list_customers()


@customer_router.patch(
    "/{customer_id}", response_model=CustomerRead, status_code=status.HTTP_200_OK
)
async def update_customer(
    customer_id: int, update_body: CustomerUpdate
) -> CustomerRead:
    """
    Update an existing customer by ID.
    Only provided fields will be updated.
    """
    customer = await customers_service.update_customer(customer_id, update_body)

    if customer is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Customer with id {customer_id} not found",
        )

    return customer


@customer_router.delete(
    "/{customer_id}", response_model=CustomerRead, status_code=status.HTTP_200_OK
)
async def delete_customer(customer_id: int) -> CustomerRead:
    """
    Soft delete a customer by marking them as inactive.
    Returns the updated customer object with active=False.
    """
    customer = await customers_service.delete_customer(customer_id)

    if customer is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Customer with id {customer_id} not found",
        )

    return customer


__all__ = ["customer_router"]
