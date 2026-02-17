"""Module containing the root app and declared routers"""

from fastapi import APIRouter
from .vendors import vendors_router
from .drinks import drink_router
from .promo_codes import promo_code_router
from .products import products_router
from .ingredients import ingredients_router
from .gift_cards import gift_cards_router
from .customers import customer_router
from .purchases import purchases_router

app_router = APIRouter()

app_router.include_router(vendors_router)
app_router.include_router(drink_router)
app_router.include_router(promo_code_router)
app_router.include_router(products_router)
app_router.include_router(ingredients_router)
app_router.include_router(gift_cards_router)
app_router.include_router(customer_router)
app_router.include_router(purchases_router)