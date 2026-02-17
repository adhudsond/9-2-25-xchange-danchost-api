from enum import Enum


class ProductTypeEnum(str, Enum):
    """Enumeration for different product types."""

    BAKED_GOOD = "baked good"
    DRINK = "drink"
    MERCHANDISE = "merchandise"


class PromoCodeDiscountType(str, Enum):
    """Enumeration for promo code discount types."""

    FLAT = "flat"
    PERCENTAGE = "percentage"


class IngredientUnitOfMeasure(str, Enum):
    """Enumeration for units of measure."""

    GRAMS = "grams"
    POUNDS = "pounds"
    CUPS = "cups"
    DRY_OUNCE = "dry ounce"
    LITERS = "liters"
    PINT = "pint"
    QUART = "quart"


