valid_gift_card_fields = {
    "active": True,
    "purchase_date": "12/11/2003",
    "initial_balance": 56.00,
    "remaining_balance": 56,
}

invalid_gift_card_fields = [
    {
        "active": True,
        "purchase_date": "2003-12-11",
        "initial_balance": 100,
        "remaining_balance": 100,
    },
    {
        "active": True,
        "purchase_date": "12-11-2003",
        "initial_balance": 100,
        "remaining_balance": 100,
    },
    {
        "active": True,
        "purchase_date": "13/40/2003",
        "initial_balance": 100,
        "remaining_balance": 100,
    },
    {
        "active": True,
        "purchase_date": "12/11/2003",
        "initial_balance": "abc",
        "remaining_balance": 100,
    },
    {
        "active": True,
        "purchase_date": "12/11/2003",
        "initial_balance": 100,
        "remaining_balance": "xyz",
    },
    {
        "active": "yes",
        "purchase_date": "12/11/2003",
        "initial_balance": 100,
        "remaining_balance": 100,
    },
]

missing_gift_card_fields = [
    {
        "purchase_date": "12/11/2003",
        "initial_balance": 100,
        "remaining_balance": 100,
    },
    {
        "active": True,
        "initial_balance": 100,
        "remaining_balance": 100,
    },
    {
        "active": True,
        "purchase_date": "12/11/2003",
        "remaining_balance": 100,
    },
    {
        "active": True,
        "purchase_date": "12/11/2003",
        "initial_balance": 100,
    },
]
