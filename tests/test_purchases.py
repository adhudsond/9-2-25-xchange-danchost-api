import pytest
import random


@pytest.mark.anyio
async def test_create_purchase_returns_201_and_purchase_object(async_client):
    payload = {
        "customer_id": 123,
        "promo_code_id": 45,
        "products": [
            {"id": 1, "amount": 3.5},
            {"id": 2, "amount": 1.0},
            {"id": 3, "amount": 2.25},
        ],
        "payment_method": "credit_card",
    }

    expected_purchase_total = round(sum([p["amount"] for p in payload["products"]]), 2)

    resp = await async_client.post("/purchases", json=payload)
    resp_data: dict = resp.json()
    returned_id = resp_data.pop("id")
    returned_purchase_date = resp_data.pop("purchase_date")
    returned_purchase_total = resp_data.pop("purchase_total")

    assert resp.status_code == 201
    assert returned_id is not None
    assert returned_purchase_date is not None
    assert expected_purchase_total == returned_purchase_total
    assert payload == resp_data


@pytest.mark.anyio
async def test_update_purchase_returns_200_and_updated_purchase_object(async_client):
    updated_fields = {
        "promo_code_id": 99,
        "products": [
            {"id": 1, "amount": 4.0},
            {"id": 2, "amount": 2.0},
        ],
        "payment_method": "paypal",
    }
    expected_purchase_total = round(
        sum([p["amount"] for p in updated_fields["products"]]), 2
    )
    resp = await async_client.put("/purchases/1", json=updated_fields)
    assert resp.status_code == 200
    resp_data: dict = resp.json()
    assert resp_data["promo_code_id"] == updated_fields["promo_code_id"]
    assert expected_purchase_total == resp_data["purchase_total"]


async def test_create_purchase_invalid_fields_returns_400(async_client):
    invalid_update_payloads = {
        "customer_id": 123,
        "promo_code_id": 45,
        "products": [
            {"id": 1, "amount": 4.0},
            {"id": 2, "amount": 2.0},
        ],
        "payment_method": "paypal",
    }
    resp = await async_client.put("/purchases/1", json=invalid_update_payloads)
    assert resp.status_code == 400


@pytest.mark.anyio
async def test_create_purchase_returns_201_and_purchase_object(async_client):
    payload = {
        "customer_id": 123,
        "promo_code_id": random.randint(10000, 99999),
        "products": [
            {"id": 1, "amount": 3.5},
            {"id": 2, "amount": 1.0},
            {"id": 3, "amount": 2.25},
        ],
        "payment_method": "credit_card",
    }

    expected_purchase_total = round(sum([p["amount"] for p in payload["products"]]), 2)

    resp = await async_client.post("/purchases", json=payload)
    resp_data: dict = resp.json()
    returned_id = resp_data.pop("id")
    returned_purchase_date = resp_data.pop("purchase_date")
    returned_purchase_total = resp_data.pop("purchase_total")

    assert resp.status_code == 201
    assert returned_id is not None
    assert returned_purchase_date is not None
    assert expected_purchase_total == returned_purchase_total
    assert payload == resp_data


@pytest.mark.anyio
async def test_update_purchase_returns_200_and_updated_purchase_object(async_client):
    updated_fields = {
        "promo_code_id": random.randint(10000, 99999),
        "products": [
            {"id": 1, "amount": 4.0},
            {"id": 2, "amount": 2.0},
        ],
        "payment_method": "paypal",
    }
    expected_purchase_total = round(
        sum([p["amount"] for p in updated_fields["products"]]), 2
    )
    resp = await async_client.put("/purchases/1", json=updated_fields)
    assert resp.status_code == 200
    resp_data: dict = resp.json()
    assert resp_data["promo_code_id"] == updated_fields["promo_code_id"]
    assert expected_purchase_total == resp_data["purchase_total"]


@pytest.mark.anyio
async def test_create_purchase_invalid_fields_returns_400(async_client):
    invalid_update_payloads = {
        "customer_id": 123,
        "promo_code_id": random.randint(10000, 99999),
        "products": [
            {"id": 1, "amount": 4.0},
            {"id": 2, "amount": 2.0},
        ],
        "payment_method": "paypal",
    }
    resp = await async_client.put("/purchases/1", json=invalid_update_payloads)
    assert resp.status_code == 400


@pytest.mark.anyio
async def test_get_purchase_by_id_returns_200_and_purchase_object(async_client):
    create_payload = {
        "customer_id": 456,
        "promo_code_id": random.randint(10000, 99999),
        "products": [
            {"id": 5, "amount": 10.0},
            {"id": 6, "amount": 15.5},
        ],
        "payment_method": "debit_card",
    }

    create_resp = await async_client.post("/purchases", json=create_payload)
    created_id = create_resp.json()["id"]

    resp = await async_client.get(f"/purchases/{created_id}")
    assert resp.status_code == 200

    resp_data = resp.json()
    assert resp_data["id"] == created_id
    assert resp_data["customer_id"] == create_payload["customer_id"]
    assert resp_data["promo_code_id"] == create_payload["promo_code_id"]
    assert resp_data["products"] == create_payload["products"]
    assert resp_data["payment_method"] == create_payload["payment_method"]
    assert resp_data["purchase_date"] is not None
    assert resp_data["purchase_total"] == 25.5
