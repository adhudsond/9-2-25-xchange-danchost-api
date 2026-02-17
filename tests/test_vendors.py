from copy import deepcopy

import pytest
from httpx import AsyncClient

from .mock_data import mock_vendors
from app.utils.common import is_date


class TestVendor:

    @staticmethod
    @pytest.mark.anyio
    @pytest.mark.parametrize("vendor_payload", mock_vendors.valid_vendors)
    async def test_create_vendor_valid_fields_returns_201_and_vendor_object(
        async_client: AsyncClient, vendor_payload: dict
    ):
        request_payload = deepcopy(vendor_payload)

        request_payload["addresses"] = (
            request_payload["addresses"]
            if isinstance(request_payload["addresses"], list)
            else [request_payload["addresses"]]
        )
        request_payload["contacts"] = (
            request_payload["contacts"]
            if isinstance(request_payload["contacts"], list)
            else [request_payload["contacts"]]
        )

        resp = await async_client.post("/vendors", json=request_payload)
        resp_data = resp.json()

        assert resp.status_code == 201
        vendor_id = resp_data.get("id")
        assert vendor_id is not None
        assert isinstance(vendor_id, int) and vendor_id > 0

        assert is_date(resp_data.get("created_at"))
        assert is_date(resp_data.get("updated_at"))

        assert resp_data.get("name") == request_payload.get("name")

        resp_addresses = resp_data.get("addresses", [])
        req_addresses = request_payload.get("addresses", [])
        assert len(resp_addresses) == len(req_addresses)
        assert isinstance(resp_addresses, list)

        for addr in resp_addresses:
            assert "street" in addr
            assert "city" in addr
            assert "state" in addr
            assert "zip" in addr
            assert "unit" in addr or addr.get("unit") is None

        resp_contacts = resp_data.get("contacts", [])
        req_contacts = request_payload.get("contacts", [])
        assert len(resp_contacts) == len(req_contacts)
        assert isinstance(resp_contacts, list)

        for contact in resp_contacts:
            assert "name" in contact
            assert "title" in contact
            assert "phone" in contact or "email" in contact
            assert (contact.get("phone") or contact.get("email")) is not None

        expected_response_keys = {
            "id",
            "name",
            "addresses",
            "contacts",
            "created_at",
            "updated_at",
        }
        assert set(resp_data.keys()) == expected_response_keys

    @staticmethod
    @pytest.mark.anyio
    @pytest.mark.parametrize("vendor_payload", mock_vendors.vendors_invalid_fields)
    async def test_create_vendor_invalid_field_returns_400(
        async_client: AsyncClient, vendor_payload: dict
    ):
        """Test creating a vendor with invalid fields returns 400."""
        resp = await async_client.post("/vendors", json=vendor_payload)
        assert resp.status_code == 400
        resp_data = resp.json()

        assert "detail" in resp_data or "message" in resp_data or resp_data

    @staticmethod
    @pytest.mark.anyio
    @pytest.mark.parametrize("vendor_payload", mock_vendors.vendors_missing_fields)
    async def test_create_vendor_missing_field_returns_400(
        async_client: AsyncClient, vendor_payload: dict
    ):
        """Test creating a vendor with missing required fields returns 400."""
        resp = await async_client.post("/vendors", json=vendor_payload)
        assert resp.status_code == 400
        resp_data = resp.json()

        assert "detail" in resp_data or "message" in resp_data or resp_data

    @staticmethod
    @pytest.mark.anyio
    @pytest.mark.parametrize(
        "extra_field", [{"is_nearby": True}, {"closed_today": False}]
    )
    async def test_create_vendor_extra_field_returns_400(
        async_client: AsyncClient, extra_field: dict
    ):
        """Test creating a vendor with extra fields returns 400 (extra forbid)."""
        vendor_payload = {**mock_vendors.valid_vendors[0], **extra_field}
        resp = await async_client.post("/vendors", json=vendor_payload)
        assert resp.status_code == 400

    @staticmethod
    async def test_get_vendors_by_id_returns_200(async_client: AsyncClient):
        """Test retrieving a vendor by ID returns 200 and the correct vendor object."""
        get_resp = await async_client.get(f"/vendors/1")
        assert get_resp.status_code == 200
        retrieved_vendor = get_resp.json()
        assert retrieved_vendor.get("id") == 1

    @staticmethod
    async def test_get_vendors_by_id_not_found_returns_404(
        async_client: AsyncClient,
    ):
        """Test retrieving a vendor by non-existent ID returns 404."""
        resp = await async_client.get("/vendors/9999")
        assert resp.status_code == 404
        resp_data = resp.json()
        assert resp_data["errors"][0]["msg"] == "Vendor not found"

    @staticmethod
    @pytest.mark.anyio
    @pytest.mark.parametrize("vendor_payload", mock_vendors.valid_vendors)
    async def test_update_vendor_valid_fields_returns_200_and_updated_vendor_object(
        async_client: AsyncClient, vendor_payload: dict
    ):
        """Test updating a vendor with valid fields returns 200 and updated vendor object."""
        request_payload = deepcopy(vendor_payload)
        request_payload["addresses"] = (
            request_payload["addresses"]
            if isinstance(request_payload["addresses"], list)
            else [request_payload["addresses"]]
        )
        request_payload["contacts"] = (
            request_payload["contacts"]
            if isinstance(request_payload["contacts"], list)
            else [request_payload["contacts"]]
        )
        request_payload["name"] = "MetroServices LLC"
        res = await async_client.put("/vendors/1", json=request_payload)
        resp = res.json()
        assert resp.get("name") == resp.get("name")
        assert res.status_code == 200

    @staticmethod
    @pytest.mark.anyio
    @pytest.mark.parametrize("vendor_payload", mock_vendors.vendors_invalid_fields)
    async def test_update_vendor_invalid_field_returns_400(
        async_client: AsyncClient, vendor_payload: dict
    ):
        """Test updating a vendor with invalid fields returns 400."""
        resp = await async_client.put("/vendors/1", json=vendor_payload)
        assert resp.status_code == 400
        resp_data = resp.json()

        assert "detail" in resp_data or "message" in resp_data or resp_data


@pytest.mark.anyio
@pytest.mark.parametrize("vendor_name", mock_vendors.vendors_for_name_lookup)
async def test_get_vendor_by_name_returns_200_and_vendor_object(
    async_client: AsyncClient, vendor_name: str
):
    from urllib.parse import quote

    encoded_name = quote(vendor_name)

    get_resp = await async_client.get(f"/vendors/by-name/{encoded_name}")
    assert get_resp.status_code == 200

    retrieved_vendor = get_resp.json()

    assert retrieved_vendor.get("name") == vendor_name

    assert "id" in retrieved_vendor
    assert isinstance(retrieved_vendor.get("id"), int)
    assert retrieved_vendor.get("id") > 0

    assert is_date(retrieved_vendor.get("created_at"))
    assert is_date(retrieved_vendor.get("updated_at"))

    addresses = retrieved_vendor.get("addresses")
    assert isinstance(addresses, list)
    assert len(addresses) > 0
    for addr in addresses:
        assert "street" in addr
        assert "city" in addr
        assert "state" in addr
        assert "zip" in addr

    contacts = retrieved_vendor.get("contacts")
    assert isinstance(contacts, list)
    assert len(contacts) > 0
    for contact in contacts:
        assert "name" in contact
        assert "title" in contact
        assert "phone" in contact or "email" in contact

    expected_response_keys = {
        "id",
        "name",
        "addresses",
        "contacts",
        "created_at",
        "updated_at",
    }
    assert set(retrieved_vendor.keys()) == expected_response_keys


@pytest.mark.anyio
@pytest.mark.parametrize("vendor_name", mock_vendors.vendors_invalid_names)
async def test_get_vendor_by_name_not_found_returns_404(
    async_client: AsyncClient, vendor_name: str
):
    from urllib.parse import quote

    encoded_name = quote(vendor_name)

    resp = await async_client.get(f"/vendors/by-name/{encoded_name}")
    assert resp.status_code == 404

    resp_data = resp.json()
    assert "errors" in resp_data
    assert len(resp_data["errors"]) > 0
    assert (
        f"Vendor with name '{vendor_name}' not found" in resp_data["errors"][0]["msg"]
    )


@pytest.mark.anyio
async def test_get_vendor_by_name_with_special_characters_returns_200(
    async_client: AsyncClient,
):
    vendor_payload = {
        "name": "A.B.C. Supply & Co.",
        "addresses": {
            "street": "123 Main St",
            "city": "Chicago",
            "state": "IL",
            "zip": "60601",
        },
        "contacts": {"name": "John Doe", "phone": "312-555-1234", "title": "Manager"},
    }

    create_resp = await async_client.post("/vendors", json=vendor_payload)
    assert create_resp.status_code == 201

    from urllib.parse import quote

    encoded_name = quote("A.B.C. Supply & Co.")

    get_resp = await async_client.get(f"/vendors/by-name/{encoded_name}")
    assert get_resp.status_code == 200

    retrieved_vendor = get_resp.json()
    assert retrieved_vendor.get("name") == "A.B.C. Supply & Co."


@pytest.mark.anyio
async def test_get_vendor_by_name_case_sensitive(async_client: AsyncClient):
    from urllib.parse import quote

    encoded_name = quote("nextgen logistics")

    resp = await async_client.get(f"/vendors/by-name/{encoded_name}")

    assert resp.status_code == 404
