from ..models.promo_code import PromoCode
from .. models.customers import Customer
from sqlalchemy import select
from ..db import db_handler
from ..exceptions import NotFoundError


"""PromoCode repository"""
class PromoCodeRepository:
    """The logic to talk to the promocodes database"""
    async def create( self, **create_props) -> PromoCode:
        customer_ids = create_props.pop("customer_ids", None)
        async with db_handler.get_async_session() as session:
            customers: list[Customer] = []
            for cid in customer_ids:
                result = await session.execute(select(Customer).where(Customer.id == cid))
                customer = result.scalar_one_or_none()
                if not customer:
                    raise NotFoundError(f"Customer with id {cid}")
                customers.append(customer)
            promo_code = PromoCode(**create_props, customers=customers)
            session.add(promo_code)
            await  session.commit()
            await session.refresh(promo_code)
            return promo_code
        
    async def update(self, promo_code_id: int, **update_props) -> PromoCode:
        """Update a promo code by its ID"""
        customer_ids = update_props.pop("customer_ids", None)
        async with db_handler.get_async_session() as session:
            if customer_ids is not None:
                customers: list[Customer] = []
                for cid in customer_ids:
                    result = await session.execute(select(Customer).where(Customer.id == cid))
                    customer = result.scalar_one_or_none()
                    if not customer:
                        raise NotFoundError(f"Customer with id {cid}")
                    customers.append(customer)
                update_props["customers"] = customers
            result = await session.execute(select(PromoCode).where(PromoCode.id == promo_code_id))
            promo_code = result.scalar_one_or_none()
            if not promo_code:
                raise NotFoundError(f"PromoCode with id {promo_code_id}")
            for key, value in update_props.items():
                setattr(promo_code, key, value)
            await session.commit()
            await session.refresh(promo_code)
            return promo_code
               
    
    async def get_by_id(self, promo_code_id: int) -> PromoCode | None:
        """Get a promo code by its ID"""
        async with db_handler.get_async_session() as session:
            result = await session.execute(select(PromoCode).where(PromoCode.id == promo_code_id))
            promo_code = result.scalar_one_or_none()
            return promo_code
        
promo_code_repository = PromoCodeRepository()