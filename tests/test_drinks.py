import pytest

@pytest.mark.anyio
async def test_create_drink_returns_201_and_drink_object(async_client):
    data = {
        "active": True,
        "description": "Healthy",
        "list_of_ingredients": [
            {"name": "sugar", "amount": 5, "unit": 0.25},
            {"name": "water", "amount": 6, "unit": 0.30},
        ],
        "name": "latte",
        "type": "coffee",
        "production_cost": 3.95,
        "markup_percentage": 0.45
    }
    resp = await async_client.post("/drinks", json=data)
    resp_data = resp.json()
    resp_data.pop("id")
    
    assert resp.status_code == 201
    assert data == resp_data
