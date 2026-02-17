valid_ingredients = {
    "active": True,
    "name": "Whole Milk",
    "purchasing_cost": 3.25,
    "unit_amount": 1.0,
    "unit_of_measure": "liters",
    "allergens": ["milk"],
}

ingredients_invalid_fields = [
    {
        "active": True,
        "name": 534,
        "purchasing_cost": 3.25,
        "unit_amount": 1.0,
        "unit_of_measure": "liters",
        "allergens": ["milk"],
    },
    {
        "active": 800,
        "name": "invalid active status",
        "purchasing_cost": 3.25,
        "unit_amount": 1.0,
        "unit_of_measure": "liters",
        "allergens": ["milk"],
    },
    {
        "active": True,
        "name": "invalid purchasing cost",
        "purchasing_cost": 3.2580099,
        "unit_amount": 1.0,
        "unit_of_measure": "liters",
        "allergens": ["milk"],
    },
    {
        "active": True,
        "name": "invalid unit amount",
        "purchasing_cost": 3.25,
        "unit_amount": "one million",
        "unit_of_measure": "liters",
        "allergens": ["milk"],
    },
    {
        "active": True,
        "name": "invalid unit of measure",
        "purchasing_cost": 3.25,
        "unit_amount": 1.0,
        "unit_of_measure": "tons",
        "allergens": ["milk"],
    },
    {
        "active": True,
        "name": "invalid allergens",
        "purchasing_cost": 3.25,
        "unit_amount": 1.0,
        "unit_of_measure": "liters",
        "allergens": "milk",
    },
]

ingredients_missing_fields = [
    {
        "name": "missing active status field",
        "purchasing_cost": 3.25,
        "unit_amount": 1.0,
        "unit_of_measure": "liters",
        "allergens": ["milk"],
    },
    {
        "active": True,
        "purchasing_cost": 3.25,
        "unit_amount": 1.0,
        "unit_of_measure": "liters",
        "allergens": ["milk"],
    },
    {
        "active": True,
        "name": "missing purchasing cost field",
        "unit_amount": 1.0,
        "unit_of_measure": "liters",
        "allergens": ["milk"],
    },
    {
        "active": True,
        "name": "missing unit amount field",
        "purchasing_cost": 3.25,
        "unit_of_measure": "liters",
        "allergens": ["milk"],
    },
    {
        "active": True,
        "name": "missing unit of measure field",
        "purchasing_cost": 3.25,
        "unit_amount": 1.0,
        "allergens": ["milk"],
    },
    {
        "active": True,
        "name": "missing allergens field",
        "purchasing_cost": 3.25,
        "unit_amount": 1.0,
        "unit_of_measure": "liters",
    },
]


def get_random_valid_ingredient() -> dict:
    """Returns a valid ingredient payload randomly selected from the valid_ingredients list."""
    import random

    return random.choice(valid_ingredients)
