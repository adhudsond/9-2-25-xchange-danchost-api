FastAPI Starter
================

This minimal starter contains a small FastAPI app with SQLAlchemy models and Alembic migration config. It's intended for teaching newcomers how to work on a team and implement small user stories. Developers should run a local Postgres instance (not provided here) and point the app at it.

Files provided to help local development:
- `.env.example` — copy to `.env` and edit `DATABASE_URL` if needed. The default points to localhost:5432.
- `scripts/run_dev.ps1` — PowerShell helper that creates `.env` from `.env.example` (if needed), runs `alembic upgrade head`, and starts the app with Uvicorn.

Quickstart
----------

1. Install Scoop

Run the following lines one at a time in Powershell:


```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
Invoke-RestMethod -Uri https://get.scoop.sh | Invoke-Expression
winget install --id=Python.Python.3.11 -e
```

2. Use Scoop to install pipx

Open a new git bash window and run:
```bash
scoop install pipx
```

and then:
```bash
pipx ensurepath
```

Once pipx is installed, close any bash windows and open a new one before trying to use it to install poetry.


3. Install Poetry using pipx

```bash
pipx install poetry
```
4. Use Poetry to install the virtual environment for this project:

For this one, make sure you open a bash to the project directory before you run the following:

```bash
poetry env use 3.11
poetry install
poetry env activate
```

5. Using PGAdmin, create a database named "expresso" and "expresso_test"
6. Updated env variables in .env folder in project root.
7. Set up db connection string in .env to match your pgostgress db settings. 

8. Create and run Alembic migrations:

```bash
poetry run alembic upgrade head
```

9. Run the app with poetry:

```
poetry run {main | dev | test | test_cov}
```

Endpoints
---------

#### Customers (/customers)
##### POST - Creates a customer and returns 201
Example:
```
{
  "active": true,
  "first_name": "Bob",
  "last_name": "Ross",
  "email": "bob.ross@example.com",
  "phone_number": "1234567890"
}

```

#### Vendors (/vendors)
##### POST - Creates a vendor and returns 201
Example:
```
{
    "name": "TechSupply Co.",
    "addresses": {
        "street": "123 Innovation Blvd",
        "unit": "Suite 200" (optional),
        "city": "Indianapolis",
        "state": "IN",
        "zip": "46204",
    } (can also take list),
    "contacts": {
        "name": "Sarah Johnson",
        "phone": "317-555-4821",
        "email": "sarah.johnson@techsupplyco.com",
        "title": "Sales Manager",
    } (can also take list)
}
```
#### Ingredients (/ingredients)
#### POST - Creates a ingredient and returns 201
Example:
```
{
    "active": true,
    "name": "Whole Milk",
    "purchasing_cost": 3.25,
    "unit_amount": 1.0,
    "unit_of_measure": "liters",
    "allergens": ["milk"]
}
```

#### Gift Cards (/giftcards)
#### POST - Creates a gift card returns 201
Example:
```
{
    "active": true,
    "purchase_date": "12/11/2003",
    "initial_balance": 56.00,
    "remaining_balance": 56
}
```

#### Products (/products)
##### POST - Creates a product and returns 201
Example:
```
{
    "name": "Organic Honey",
    "type": "food",
    "active": true,
    "purchasing_cost": 12.5,
    "vendor_id": 1,
    "allergen_list": ["honey"],
    "markup_percentage": 25.0
}
```

#### Drinks (/drinks)
#### POST - Creates a drink and returns 201
Example:
```
{
    "active": true,
    "description": "Healthy",
    "list_of_ingredients": [
        {"name": "sugar", "amount": 5, "unit": 0.25},
        {"name": "water", "amount": 6, "unit": 0.30}
    ],
    "name": "latte",
    "type": "coffee",
    "production_cost": 3.95,
    "markup_percentage": 0.45
}
```

#### Purchases (/purchases)
##### POST - Creates a purchase and returns 201
Example:
```
{
    "customer_id": 123,
    "promo_code_id": 45,
    "products": [
        {"id": 1, "amount": 3.5},
        {"id": 2, "amount": 1.0},
        {"id": 3, "amount": 2.25},
    ],
    "payment_method": "credit_card"
}
```
#### Promo codes(/promocodes)
#### POST - Creates a promo code and returns 201
Example:
```
{
    "name": "Winter25",
    "description":"25 off Winter sale",
    "type": "percentage",
    "amount": 25,
    "start_date": "2025-11-20",
    "end_date": "2026-1-20"
}
```
Testing
---------
The application uses pytest for testing. pytest-cov and coverage modules are also included in the project modules. <br>
To run tests simply run this command:
```
poetry pytest
```
