import pytest
from copy import deepcopy
from httpx import AsyncClient
from .mock_data import mock_gift_cards
from app.utils.common import is_date


class TestGiftCards:

    @pytest.mark.anyio
    async def test_create_gift_card_valid_fields_returns_201(
        self, async_client: AsyncClient
    ):
        create_data = mock_gift_cards.valid_gift_card_fields
        resp = await async_client.post("/giftcards", json=create_data)
        resp_data = resp.json()

        assert resp.status_code == 201
        expected_keys = {
            "id",
            "code",
            "active",
            "purchase_date",
            "initial_balance",
            "remaining_balance",
            "created_at",
            "updated_at",
        }
        assert set(resp_data.keys()) == expected_keys
        assert resp_data["active"] is True
        assert resp_data["purchase_date"] == create_data["purchase_date"]
        assert resp_data["initial_balance"] == create_data["initial_balance"]
        assert resp_data["remaining_balance"] == create_data["remaining_balance"]
        assert is_date(resp_data.get("created_at"))
        assert is_date(resp_data.get("updated_at"))
        parts = resp_data["code"].split("-")
        assert len(parts) == 4
        assert all(len(p) == 4 for p in parts)

    @pytest.mark.anyio
    async def test_get_gift_card_by_id_returns_200(self, async_client: AsyncClient):
        get_data = mock_gift_cards.valid_gift_card_fields
        resp = await async_client.get("/giftcards/id/1")
        resp_data = resp.json()

        assert resp.status_code == 200
        expected_keys = {
            "id",
            "code",
            "active",
            "purchase_date",
            "initial_balance",
            "remaining_balance",
            "created_at",
            "updated_at",
        }
        assert set(resp_data.keys()) == expected_keys
        assert resp_data["active"] is True
        assert resp_data["purchase_date"] == get_data["purchase_date"]
        assert resp_data["initial_balance"] == get_data["initial_balance"]
        assert resp_data["remaining_balance"] == get_data["remaining_balance"]
        assert is_date(resp_data.get("created_at"))
        assert is_date(resp_data.get("updated_at"))

    @pytest.mark.anyio
    async def test_get_gift_card_by_code_returns_200(self, async_client: AsyncClient):

        create_data = mock_gift_cards.valid_gift_card_fields
        create_resp = await async_client.post("/giftcards", json=create_data)
        create_resp_data = create_resp.json()
        code = create_resp_data["code"]

        resp = await async_client.get(f"/giftcards/code/{code}")
        resp_data = resp.json()

        assert resp.status_code == 200
        expected_keys = {
            "id",
            "code",
            "active",
            "purchase_date",
            "initial_balance",
            "remaining_balance",
            "created_at",
            "updated_at",
        }
        assert set(resp_data.keys()) == expected_keys
        assert resp_data["active"] is True
        assert resp_data["purchase_date"] == create_resp_data["purchase_date"]
        assert resp_data["initial_balance"] == create_resp_data["initial_balance"]
        assert resp_data["remaining_balance"] == create_resp_data["remaining_balance"]
        assert is_date(resp_data.get("created_at"))
        assert is_date(resp_data.get("updated_at"))
        parts = resp_data["code"].split("-")
        assert len(parts) == 4
        assert all(len(p) == 4 for p in parts)


class TestGiftCards:
    @pytest.mark.anyio
    async def test_update_gift_card_valid_fields_returns_200_and_gift_card_object(
        self,
        async_client: AsyncClient,
    ):
        create_payload = {
            "code": "ABC1-EFG2-IJK3-MNO4",
            "active": True,
            "purchase_date": "08/15/2023",
            "initial_balance": 56.90,
            "remaining_balance": 100.45,
        }
        create_resp = await async_client.post("/giftcards", json=create_payload)
        assert create_resp.status_code == 201
        giftcard_id = create_resp.json()["id"]

        updated_payload = {
            "code": "WXYZ-1234-ABCD-5678",
            "active": True,
            "purchase_date": "08/15/2023",
            "initial_balance": 57,
            "remaining_balance": 10,
        }

        resp = await async_client.put(
            f"/giftcards/update/{giftcard_id}", json=updated_payload
        )
        resp_data = resp.json()
        assert resp.status_code == 200

        resp_data = resp.json()

        assert resp.status_code == 200
        assert resp_data["id"] == giftcard_id
        assert resp_data["code"] == updated_payload["code"]
        assert resp_data["active"] == updated_payload["active"]
        assert resp_data["initial_balance"] == updated_payload["initial_balance"]
        assert resp_data["remaining_balance"] == updated_payload["remaining_balance"]
        assert resp_data["purchase_date"] == updated_payload["purchase_date"]

    @pytest.mark.anyio
    @pytest.mark.parametrize(
        "invalid_create_data", mock_gift_cards.invalid_gift_card_fields
    )
    async def test_create_gift_card_invalid_fields_returns_400(
        self, async_client: AsyncClient, invalid_create_data
    ):
        resp = await async_client.post("/giftcards", json=invalid_create_data)
        assert resp.status_code == 400
        resp_json = resp.json()
        assert "errors" in resp_json
        assert isinstance(resp_json["errors"], list)

    @pytest.mark.anyio
    @pytest.mark.parametrize(
        "missing_create_data", mock_gift_cards.missing_gift_card_fields
    )
    async def test_create_gift_card_missing_fields_returns_400(
        self, async_client: AsyncClient, missing_create_data
    ):
        resp = await async_client.post("/giftcards", json=missing_create_data)
        assert resp.status_code == 400
        resp_json = resp.json()
        assert "errors" in resp_json
        assert isinstance(resp_json["errors"], list)
