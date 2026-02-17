valid_promo_codes = [
    {
        "name": "FALL2025",
        "description": "Get the best deals for the fall!",
        "type": "percentage",
        "amount": 25.0,
        "start_date": "10/20/2026",
        "end_date": "11/10/2026",
        "customer_ids": [1],
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": "SUMMER2026",
        "description": "Hot summer sale!",
        "type": "flat",
        "amount": 25.50,
        "start_date": "06/10/2026",
        "end_date": "08/12/2026",
        "customer_ids": [1, 2],
        "minimum_purchase_amount": 30.00,
    },
    {
        "name": "SPRING2026",
        "description": "Fresh spring discounts!",
        "type": "percentage",
        "amount": 50.0,
        "start_date": "03/23/2026",
        "end_date": "05/15/2026",
        "customer_ids": [2],
        "minimum_purchase_amount": 20.00,
    },
]

promo_code_invalid_fields = [
    {
        "name": "FALL2026!", # punctuation not allowed
        "description": "Get the best deals for the fall!",
        "type": "percentage",
        "amount": 25.0,
        "start_date": "09/10/2026",
        "end_date": "11/10/2026",
        "customer_ids": [0],
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": "FALL 25", # space not allowed
        "description": "35 percent off!",
        "type": "percentage",
        "amount": 35,
        "start_date": "9/10/2026",
        "end_date": "10/11/2026",
        "customer_ids": [1],
        "minimum_purchase_amount": 25.00,
    },
    {
        "name": "FALL2026",
        "description": "Get the best deals for the fall!",
        "type": "percentage",
        "amount": 30.0,
        "start_date": "09/10/2026",
        "end_date": "05/10/2026", # start date should be before end date
        "customer_ids": [1],
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": "SPRING2026",
        "description": "Get the best deals for the spring!",
        "type": "percentage",
        "amount": 25.50, # amount should be whole number for percentage type
        "start_date": "05/10/2026",
        "customer_ids": [1],
        "end_date": "06/10/2026",
        "minimum_purchase_amount": 80.00,
    },
    {
        "name": "SPRING2027",
        "description": "SpringDeals", # description missing spaces
        "type": "flat",
        "amount": 25.50, 
        "start_date": "05/10/2027",
        "customer_ids": [],
        "end_date": "06/10/2027",
        "minimum_purchase_amount": 80.00,
    },
]

promo_codes_missing_fields = [
    {
        "description": "Get the best deals for the fall!", #missing name
        "type": "percentage",
        "amount": 25.0,
        "start_date": "09/10/2026",
        "end_date": "11/20/2026",
        "customer_ids": [1],
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": "SPRING2026",
        "type": "percentage", #missing description
        "amount": 25.0,
        "start_date": "05/10/2026",
        "end_date": "07/15/2026",
        "customer_ids": [1],
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": "FALL2025",
        "description": "Get the best deals for the fall!", #missing type and start date
        "amount": 25.0,
        "end_date": "11/10/2026",
        "customer_ids": [1],
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": "FALL2025",
        "description": "Get the best deals for the fall!",
        "type": "percentage",
        "amount": 25.0,
        "start_date": "09/10/2026", #missing customer ids
        "end_date": "10/15/2026", 
        "minimum_purchase_amount": 20.00,
    },
]