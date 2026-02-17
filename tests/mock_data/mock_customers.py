valid_customers = [
    {
        "active": True,
        "first_name": "Bob",
        "last_name": "Ross",
        "email": "bob.ross@example.com",
        "phone_number": "1234567890",
        "lifetime_spent": 0.00,
    },
    {
        "active": False,
        "first_name": "Alice",
        "last_name": "Johnson",
        "email": "alice.johnson@example.com",
        "phone_number": "0987654321",
        "lifetime_spent": 0.00,
    },
]

customers_invalid_fields = [
    {
        "active": "yes",  # should be bool
        "first_name": "Bob",
        "last_name": "Ross",
        "email": "bob.ross@example.com",
        "phone_number": "1234567890",
        "lifetime_spent": 0.00,
    },
    {
        "active": True,
        "first_name": "Bob123",  # invalid characters
        "last_name": "Ross",
        "email": "bob.ross@example.com",
        "phone_number": "1234567890",
        "lifetime_spent": 0.00,
    },
    {
        "active": True,
        "first_name": "Bob",
        "last_name": "Ross",
        "email": "not-an-email",  # invalid email
        "phone_number": "1234567890",
        "lifetime_spent": 0.00,
    },
    {
        "active": True,
        "first_name": "Bob",
        "last_name": "Ross",
        "email": "bob.ross@example.com",
        "phone_number": "12345",  # invalid phone length
        "lifetime_spent": 0.00,
    },
    {
        "active": True,
        "first_name": "Bob",
        "last_name": "Ross",
        "email": "bob.ross@example.com",
        "phone_number": "1234567890",
        "lifetime_spent": "not-a-number",  # invalid decimal
    },
]

customers_missing_fields = [
    {
        "last_name": "Ross",
        "email": "bob.ross@example.com",
        "phone_number": "1234567890",
        "lifetime_spent": 0.00,
    },
    {
        "first_name": "Bob",
        "email": "bob.ross@example.com",
        "phone_number": "1234567890",
        "lifetime_spent": 0.00,
    },
    {
        "first_name": "Bob",
        "last_name": "Ross",
        "phone_number": "1234567890",
        "lifetime_spent": 0.00,
    },
    {
        "first_name": "Bob",
        "last_name": "Ross",
        "email": "bob.ross@example.com",
        "lifetime_spent": 0.00,
    },
    {
        "first_name": "Bob",
        "last_name": "Ross",
        "email": "bob.ross@example.com",
        "phone_number": "1234567890",
    },
]


def get_random_valid_customer() -> dict:
    """Returns a valid customer payload randomly selected from the valid_customers list."""
    import random

    return random.choice(valid_customers)
