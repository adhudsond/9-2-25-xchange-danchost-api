from pytest import mark
from httpx import AsyncClient
from copy import deepcopy
from .mock_data import mock_products
from app.utils.common import is_date


class TestProductAPI:

    @staticmethod
    @mark.anyio
    @mark.parametrize("product_payload", mock_products.valid_products)
    async def test_create_product_valid_fields_returns_201_and_product_object(
        async_client: AsyncClient, product_payload: dict
    ):
        """Test creating a product with valid fields returns 201 and correct product object."""
        request_payload = deepcopy(product_payload)
        resp = await async_client.post("/products", json=request_payload)
        resp_data = resp.json()

        
        product_id = resp_data.get("id")
        assert resp.status_code == 201
        assert product_id is not None
        assert isinstance(product_id, int) and product_id > 0

        
        assert is_date(resp_data.get("created_at"))
        assert is_date(resp_data.get("updated_at"))

        
        assert resp_data.get("name") == request_payload.get("name")
        assert resp_data.get("type") == request_payload.get("type")
        assert resp_data.get("active") == request_payload.get("active", True)
        assert resp_data.get("vendor_id") is not None
        assert (
            isinstance(resp_data.get("vendor_id"), int)
            and resp_data.get("vendor_id") > 0
        )

        
        assert round(float(resp_data["purchasing_cost"]), 2) == round(
            float(request_payload["purchasing_cost"]), 2
        )
        assert round(float(resp_data["markup_percentage"]), 2) == round(
            float(request_payload["markup_percentage"]), 2
        )

        resp_allergens = sorted(resp_data.get("allergen_list", []))
        req_allergens = sorted(request_payload.get("allergen_list", []))
        assert isinstance(resp_data.get("allergen_list"), list)
    
        assert resp_allergens == req_allergens

        expected_response_keys = {
            "id",
            "name",
            "type",
            "active",
            "purchasing_cost",
            "markup_percentage",
            "allergen_list",
            "vendor_id",
            "created_at",
            "updated_at",
        }
        assert set(resp_data.keys()) == expected_response_keys

    @staticmethod
    @mark.anyio
    @mark.parametrize("product_payload", mock_products.products_invalid_fields)
    async def test_create_product_invalid_field_returns_400(
        async_client: AsyncClient, product_payload: dict
    ):
        resp = await async_client.post("/products", json=product_payload)
        assert resp.status_code == 400
        resp_data = resp.json()
        
        assert "detail" in resp_data or "message" in resp_data or resp_data

    @staticmethod
    @mark.anyio
    @mark.parametrize("product_payload", mock_products.products_missing_fields)
    async def test_create_product_missing_field_returns_400(
        async_client: AsyncClient, product_payload: dict
    ):
        resp = await async_client.post("/products", json=product_payload)
        assert resp.status_code == 400
        resp_data = resp.json()
        
        assert "detail" in resp_data or "message" in resp_data or resp_data



    @staticmethod
    @mark.anyio
    @mark.parametrize(
        "extra_field", [{"stock_count": 100}, {"expiration_date": "2025-12-31"}]
    )
    async def test_create_product_extra_field_returns_400(
        async_client: AsyncClient, extra_field: dict
    ):
        """Test creating a product with extra fields returns 400 (extra forbid)."""
        product_payload = {**mock_products.valid_products[0], **extra_field}
        resp = await async_client.post("/products", json=product_payload)
        assert resp.status_code == 400
