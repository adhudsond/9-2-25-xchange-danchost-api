import pprint
import pytest
from .mock_data.mock_promo_codes import (
    valid_promo_codes,
    promo_code_invalid_fields,
    promo_codes_missing_fields,
)
from httpx import AsyncClient
from .mock_data.mock_customers import valid_customers


class TestPromoCode:

    @staticmethod
    @pytest.fixture(scope="class", autouse=True)
    async def customer_ids(async_client):
        customer_ids: list[int] = []
        for customer in valid_customers:
            res = await async_client.post("/customers", json=customer)
            _customer = res.json()
            customer_ids.append(_customer.get("id"))
        yield

    @staticmethod
    @pytest.mark.anyio
    @pytest.mark.parametrize("valid_promo_code", valid_promo_codes)
    async def test_create_promo_code_returns_201_and_promo_code_object(
        async_client,
        valid_promo_code,
    ):
        """Test creating a promo code with valid fields returns 201 and correct promo code object."""
        expected_extra_fields = {
            "id",
            "created_at",
            "updated_at",
        }

        resp = await async_client.post("/promocodes", json=valid_promo_code)
        assert resp.status_code == 201
        data = resp.json()

        for field in valid_promo_code.keys():
            assert valid_promo_code.get(field, None) == data.get(field, None)

        for field in expected_extra_fields:
            assert data.get(field, None) is not None

    @staticmethod
    @pytest.mark.anyio
    @pytest.mark.parametrize("promo_code_invalid_fields", promo_code_invalid_fields)
    async def test_create_promo_code_invalid_field_returns_400(
        async_client: AsyncClient, promo_code_invalid_fields
    ):
        """Test creating a promo code with invalid fields returns 400."""
        resp = await async_client.post("/promocodes", json=promo_code_invalid_fields)
        assert resp.status_code == 400

    @staticmethod
    @pytest.mark.anyio
    @pytest.mark.parametrize("promo_code_payload", promo_codes_missing_fields)
    async def test_create_promo_code_missing_field_returns_400(
        async_client: AsyncClient, promo_code_payload: dict
    ):
        resp = await async_client.post("/promocodes", json=promo_code_payload)
        assert resp.status_code == 400

    @staticmethod
    @pytest.mark.anyio
    async def test_get_promo_code_by_id_returns_200_and_promo_code_object(
        async_client: AsyncClient,
    ):
        res = await async_client.get("/promocodes/1")
        assert res.status_code == 200

    @staticmethod
    @pytest.mark.anyio
    async def test_update_promo_code_returns_200_and_updated_promo_code_object(
        async_client: AsyncClient,
    ):
        update_payload = {
            "name": "UPDATED2025",
            "customer_ids": [1, 2],
        }
        res = await async_client.put("/promocodes/1", json=update_payload)
        assert res.status_code == 200
        data = res.json()
        for key, value in update_payload.items():
            assert data.get(key) == value

    @staticmethod
    @pytest.mark.anyio
    async def test_patch_start_date_returns_200_and_updated_promo_code(
        async_client: AsyncClient,
    ):
        patch_payload = {"start_date": "09/15/2026"}
        res = await async_client.patch("/promocodes/1/start-date", json=patch_payload)
        assert res.status_code == 200
        data = res.json()
        assert data.get("start_date") == patch_payload.get("start_date")

    @staticmethod
    @pytest.mark.anyio
    async def test_patch_end_date_returns_200_and_updated_promo_code(
        async_client: AsyncClient,
    ):
        patch_payload = {"end_date": "12/20/2026"}
        res = await async_client.patch("/promocodes/1/end-date", json=patch_payload)
        assert res.status_code == 200
        data = res.json()
        assert data.get("end_date") == patch_payload.get("end_date")

    @staticmethod
    @pytest.mark.anyio
    async def test_patch_start_date_with_past_date_returns_400(
        async_client: AsyncClient,
    ):
        patch_payload = {"start_date": "01/01/2020"}
        res = await async_client.patch("/promocodes/1/start-date", json=patch_payload)
        assert res.status_code == 400

    @staticmethod
    @pytest.mark.anyio
    async def test_patch_end_date_with_past_date_returns_400(
        async_client: AsyncClient,
    ):
        patch_payload = {"end_date": "01/01/2020"}
        res = await async_client.patch("/promocodes/1/end-date", json=patch_payload)
        assert res.status_code == 400

    @staticmethod
    @pytest.mark.anyio
    async def test_patch_start_date_nonexistent_promo_code_returns_404(
        async_client: AsyncClient,
    ):
        patch_payload = {"start_date": "09/15/2026"}
        res = await async_client.patch(
            "/promocodes/99999/start-date", json=patch_payload
        )
        assert res.status_code == 404

    @staticmethod
    @pytest.mark.anyio
    async def test_patch_end_date_nonexistent_promo_code_returns_404(
        async_client: AsyncClient,
    ):
        patch_payload = {"end_date": "12/20/2026"}
        res = await async_client.patch("/promocodes/99999/end-date", json=patch_payload)
        assert res.status_code == 404

    @staticmethod
    @pytest.mark.anyio
    async def test_patch_start_date_invalid_date_format_returns_400(
        async_client: AsyncClient,
    ):
        patch_payload = {"start_date": "invalid-date"}
        res = await async_client.patch("/promocodes/1/start-date", json=patch_payload)
        assert res.status_code == 400

    @staticmethod
    @pytest.mark.anyio
    async def test_patch_end_date_invalid_date_format_returns_400(
        async_client: AsyncClient,
    ):
        patch_payload = {"end_date": "invalid-date"}
        res = await async_client.patch("/promocodes/1/end-date", json=patch_payload)
        assert res.status_code == 400

    @staticmethod
    @pytest.mark.anyio
    async def test_patch_start_date_only_updates_start_date(
        async_client: AsyncClient,
    ):
        get_res = await async_client.get("/promocodes/1")
        original_data = get_res.json()

        patch_payload = {"start_date": "09/20/2026"}
        patch_res = await async_client.patch(
            "/promocodes/1/start-date", json=patch_payload
        )
        assert patch_res.status_code == 200
        updated_data = patch_res.json()

        assert updated_data.get("start_date") == patch_payload.get("start_date")
        assert updated_data.get("end_date") == original_data.get("end_date")
        assert updated_data.get("name") == original_data.get("name")
        assert updated_data.get("description") == original_data.get("description")

    @staticmethod
    @pytest.mark.anyio
    async def test_patch_end_date_only_updates_end_date(
        async_client: AsyncClient,
    ):
        get_res = await async_client.get("/promocodes/1")
        original_data = get_res.json()

        patch_payload = {"end_date": "12/25/2026"}
        patch_res = await async_client.patch(
            "/promocodes/1/end-date", json=patch_payload
        )
        assert patch_res.status_code == 200
        updated_data = patch_res.json()

        assert updated_data.get("end_date") == patch_payload.get("end_date")
        assert updated_data.get("start_date") == original_data.get("start_date")
        assert updated_data.get("name") == original_data.get("name")
        assert updated_data.get("description") == original_data.get("description")
