from copy import deepcopy
import pytest
from httpx import AsyncClient
from .mock_data import mock_ingredients
from app.utils.common import is_date


class TestIngredient:

    @pytest.mark.anyio
    async def test_create_ingredient_valid_fields_returns_201_and_ingredient_object(
        self,
        async_client: AsyncClient,
    ):
        request_payload = deepcopy(mock_ingredients.valid_ingredients)

        resp = await async_client.post("/ingredients", json=request_payload)
        resp_data = resp.json()

        assert resp.status_code == 201
        ingredient_id = resp_data.get("id")
        assert ingredient_id is not None
        assert isinstance(ingredient_id, int) and ingredient_id > 0
        assert is_date(resp_data.get("created_at"))
        assert is_date(resp_data.get("updated_at"))
        assert resp_data.get("name") == request_payload.get("name")
        assert resp_data.get("active") == request_payload.get("active")
        assert resp_data.get("purchasing_cost") == request_payload.get(
            "purchasing_cost"
        )
        assert resp_data.get("unit_amount") == request_payload.get("unit_amount")
        assert resp_data.get("unit_of_measure") == request_payload.get(
            "unit_of_measure"
        )
        assert resp_data.get("allergens") == request_payload.get("allergens")

        expected_response_keys = {
            "id",
            "name",
            "active",
            "purchasing_cost",
            "unit_amount",
            "unit_of_measure",
            "allergens",
            "created_at",
            "updated_at",
        }
        assert set(resp_data.keys()) == expected_response_keys

    @pytest.mark.anyio
    @pytest.mark.parametrize(
        "ingredient_payload", mock_ingredients.ingredients_invalid_fields
    )
    async def test_create_ingredient_invalid_field_returns_400(
        self, async_client: AsyncClient, ingredient_payload: dict
    ):
        """Test creating an ingredient with invalid fields returns 400 or raises TypeError for name as int."""

        if isinstance(ingredient_payload.get("name"), int):
            with pytest.raises(TypeError, match="Value must be string."):
                await async_client.post("/ingredients", json=ingredient_payload)
        else:
            resp = await async_client.post("/ingredients", json=ingredient_payload)
            assert resp.status_code == 400
            resp_data = resp.json()
            assert "detail" in resp_data or "message" in resp_data or resp_data

    @pytest.mark.anyio
    @pytest.mark.parametrize(
        "ingredient_payload", mock_ingredients.ingredients_missing_fields
    )
    async def test_create_ingredient_missing_field_returns_400(
        self, async_client: AsyncClient, ingredient_payload: dict
    ):
        """Test creating an ingredient with missing required fields returns 400."""
        resp = await async_client.post("/ingredients", json=ingredient_payload)
        assert resp.status_code == 400
        resp_data = resp.json()
        assert "detail" in resp_data or "message" in resp_data or resp_data

    @pytest.mark.anyio
    async def test_update_ingredient_valid_fields_returns_200_and_ingredient_object(
        self,
        async_client: AsyncClient,
    ):
        request_payload = deepcopy(mock_ingredients.valid_ingredients)

        resp = await async_client.put("/ingredients/1", json=request_payload)
        resp_data = resp.json()

        assert resp.status_code == 200
        ingredient_id = resp_data.get("id")
        assert ingredient_id is not None
        assert isinstance(ingredient_id, int) and ingredient_id > 0
        assert is_date(resp_data.get("created_at"))
        assert is_date(resp_data.get("updated_at"))
        assert resp_data.get("name") == request_payload.get("name")
        assert resp_data.get("active") == request_payload.get("active")
        assert resp_data.get("purchasing_cost") == request_payload.get(
            "purchasing_cost"
        )
        assert resp_data.get("unit_amount") == request_payload.get("unit_amount")
        assert resp_data.get("unit_of_measure") == request_payload.get(
            "unit_of_measure"
        )
        assert resp_data.get("allergens") == request_payload.get("allergens")

        expected_response_keys = {
            "id",
            "name",
            "active",
            "purchasing_cost",
            "unit_amount",
            "unit_of_measure",
            "allergens",
            "created_at",
            "updated_at",
        }

        assert set(resp_data.keys()) == expected_response_keys
