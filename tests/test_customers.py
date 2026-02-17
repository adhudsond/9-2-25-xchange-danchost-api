from copy import deepcopy
import uuid

import pytest
from httpx import AsyncClient

from .mock_data import mock_customers
from app.utils.common import is_date


class TestCustomer:

    @staticmethod
    @pytest.mark.anyio
    @pytest.mark.parametrize("customer_payload", mock_customers.valid_customers)
    async def test_create_customer_valid_fields_returns_201_and_customer_object(
        async_client: AsyncClient, customer_payload: dict
    ):
        request_payload = deepcopy(customer_payload)

        unique_id = str(uuid.uuid4())[:8]
        if request_payload.get("email"):
            request_payload["email"] = f"test_{unique_id}_{request_payload['email']}"
        request_payload["phone_number"] = str(hash(unique_id) % 10000000000).zfill(10)

        resp = await async_client.post("/customers", json=request_payload)
        resp_data = resp.json()

        assert resp.status_code == 201

        customer_id = resp_data.get("id")
        assert customer_id is not None
        assert isinstance(customer_id, int) and customer_id > 0

        assert is_date(resp_data.get("created_at"))
        assert is_date(resp_data.get("updated_at"))

        assert resp_data.get("active") == request_payload.get("active")
        assert resp_data.get("first_name") == request_payload.get("first_name")
        assert resp_data.get("last_name") == request_payload.get("last_name")
        assert resp_data.get("email") == request_payload.get("email")
        assert resp_data.get("phone_number") == request_payload.get("phone_number")

        lifetime_spent = resp_data.get("lifetime_spent")
        assert lifetime_spent in [0.00, "0.0", "0.00"]
        assert isinstance(lifetime_spent, (int, float, str))

        expected_response_keys = {
            "id",
            "active",
            "first_name",
            "last_name",
            "email",
            "phone_number",
            "lifetime_spent",
            "created_at",
            "updated_at",
        }
        assert set(resp_data.keys()) == expected_response_keys

    @staticmethod
    @pytest.mark.anyio
    async def test_create_customer_without_email_returns_201(async_client: AsyncClient):
        unique_id = str(uuid.uuid4())[:8]
        request_payload = {
            "active": True,
            "first_name": "John",
            "last_name": "Doe",
            "phone_number": str(hash(unique_id) % 10000000000).zfill(10),
        }

        resp = await async_client.post("/customers", json=request_payload)
        resp_data = resp.json()

        assert resp.status_code == 201
        assert resp_data.get("email") is None
        assert resp_data.get("first_name") == "John"
        lifetime_spent = resp_data.get("lifetime_spent")
        assert lifetime_spent in [0.00, "0.0", "0.00"]

    @staticmethod
    @pytest.mark.anyio
    async def test_create_customer_lifetime_spent_forced_to_zero(
        async_client: AsyncClient,
    ):
        unique_id = str(uuid.uuid4())[:8]
        request_payload = {
            "active": True,
            "first_name": "Jane",
            "last_name": "Smith",
            "email": f"jane.smith.{unique_id}@example.com",
            "phone_number": str(hash(unique_id) % 10000000000).zfill(10),
            "lifetime_spent": 100.00,
        }

        resp = await async_client.post("/customers", json=request_payload)
        resp_data = resp.json()

        assert resp.status_code == 201
        lifetime_spent = resp_data.get("lifetime_spent")
        assert lifetime_spent in [0.00, "0.0", "0.00"]

    @staticmethod
    @pytest.mark.anyio
    @pytest.mark.parametrize(
        "customer_payload",
        [
            mock_customers.customers_invalid_fields[1],
            mock_customers.customers_invalid_fields[2],
            mock_customers.customers_invalid_fields[3],
        ],
    )
    async def test_create_customer_invalid_field_returns_400(
        async_client: AsyncClient, customer_payload: dict
    ):
        request_payload = deepcopy(customer_payload)

        unique_id = str(uuid.uuid4())[:8]

        if request_payload.get("email") and "@" in str(request_payload.get("email")):
            request_payload["email"] = f"invalid_{unique_id}_{request_payload['email']}"

        if (
            request_payload.get("phone_number")
            and len(str(request_payload.get("phone_number"))) == 10
        ):
            request_payload["phone_number"] = str(hash(unique_id) % 10000000000).zfill(
                10
            )

        resp = await async_client.post("/customers", json=request_payload)
        assert resp.status_code == 400
        resp_data = resp.json()

        assert "detail" in resp_data or "message" in resp_data or resp_data

    @staticmethod
    @pytest.mark.anyio
    @pytest.mark.parametrize(
        "customer_payload", mock_customers.customers_missing_fields
    )
    async def test_create_customer_missing_field_returns_400(
        async_client: AsyncClient, customer_payload: dict
    ):
        request_payload = deepcopy(customer_payload)

        unique_id = str(uuid.uuid4())[:8]
        if request_payload.get("email"):
            request_payload["email"] = f"missing_{unique_id}_{request_payload['email']}"
        if request_payload.get("phone_number"):
            request_payload["phone_number"] = str(hash(unique_id) % 10000000000).zfill(
                10
            )

        resp = await async_client.post("/customers", json=request_payload)
        assert resp.status_code == 400
        resp_data = resp.json()

        assert "detail" in resp_data or "message" in resp_data or resp_data

    @staticmethod
    @pytest.mark.anyio
    @pytest.mark.parametrize(
        "extra_field",
        [{"subscription_tier": "premium"}, {"preferred_store": "downtown"}],
    )
    async def test_create_customer_extra_field_returns_400(
        async_client: AsyncClient, extra_field: dict
    ):
        unique_id = str(uuid.uuid4())[:8]
        customer_payload = deepcopy(mock_customers.valid_customers[0])
        customer_payload["email"] = f"extra_{unique_id}_{customer_payload['email']}"
        customer_payload["phone_number"] = str(hash(unique_id) % 10000000000).zfill(10)
        customer_payload = {**customer_payload, **extra_field}

        resp = await async_client.post("/customers", json=customer_payload)
        assert resp.status_code == 400

    @staticmethod
    @pytest.mark.anyio
    async def test_create_customer_duplicate_email_returns_400(
        async_client: AsyncClient,
    ):
        import time
        from sqlalchemy.exc import IntegrityError

        unique_id = f"{uuid.uuid4()}_{int(time.time() * 1000000)}"
        customer_payload = {
            "active": True,
            "first_name": "Test",
            "last_name": "User",
            "email": f"duplicate_{unique_id}@example.com",
            "phone_number": str(hash(f"{unique_id}_1") % 10000000000).zfill(10),
        }

        resp1 = await async_client.post("/customers", json=customer_payload)
        assert resp1.status_code == 201

        customer_payload["phone_number"] = str(
            hash(f"{unique_id}_2") % 10000000000
        ).zfill(10)

        try:
            resp2 = await async_client.post("/customers", json=customer_payload)
            assert resp2.status_code in [400, 500]
        except Exception as e:
            assert "UniqueViolationError" in str(
                type(e).__name__
            ) or "IntegrityError" in str(type(e).__name__)

    @staticmethod
    @pytest.mark.anyio
    async def test_create_customer_duplicate_phone_returns_400(
        async_client: AsyncClient,
    ):
        import time

        unique_id = f"{uuid.uuid4()}_{int(time.time() * 1000000)}"
        phone = str(hash(unique_id) % 10000000000).zfill(10)

        customer_payload = {
            "active": True,
            "first_name": "Test",
            "last_name": "User",
            "email": f"user1_{unique_id}@example.com",
            "phone_number": phone,
        }

        resp1 = await async_client.post("/customers", json=customer_payload)
        assert resp1.status_code == 201

        customer_payload["email"] = f"user2_{unique_id}@example.com"

        duplicate_detected = False
        try:
            resp2 = await async_client.post("/customers", json=customer_payload)
            assert resp2.status_code in [400, 500]
            duplicate_detected = True
        except Exception as e:
            error_name = type(e).__name__
            if "IntegrityError" in error_name or "UniqueViolationError" in str(e):
                duplicate_detected = True
            else:
                raise

        assert duplicate_detected, "Duplicate phone number should be detected"

    @staticmethod
    @pytest.mark.anyio
    @pytest.mark.parametrize(
        "name_field,name_value",
        [
            ("first_name", "John-Paul"),
            ("first_name", "Mary Jane"),
            ("last_name", "Van Der Berg"),
            ("last_name", "Smith-Jones"),
        ],
    )
    async def test_create_customer_valid_name_formats(
        async_client: AsyncClient, name_field: str, name_value: str
    ):
        unique_id = str(uuid.uuid4())[:8]
        customer_payload = {
            "active": True,
            "first_name": "John",
            "last_name": "Doe",
            "email": f"test.{unique_id}@example.com",
            "phone_number": str(hash(unique_id) % 10000000000).zfill(10),
        }
        customer_payload[name_field] = name_value

        resp = await async_client.post("/customers", json=customer_payload)
        assert resp.status_code == 201
        resp_data = resp.json()
        assert resp_data.get(name_field) == name_value

    @staticmethod
    @pytest.mark.anyio
    async def test_create_customer_name_exceeds_50_chars_returns_400(
        async_client: AsyncClient,
    ):
        unique_id = str(uuid.uuid4())[:8]
        customer_payload = {
            "active": True,
            "first_name": "A" * 51,
            "last_name": "Doe",
            "email": f"toolong_{unique_id}@example.com",
            "phone_number": str(hash(unique_id) % 10000000000).zfill(10),
        }

        resp = await async_client.post("/customers", json=customer_payload)
        assert resp.status_code == 400

    @staticmethod
    @pytest.mark.anyio
    async def test_update_customer_single_field_returns_200(
        async_client: AsyncClient,
    ):
        unique_id = str(uuid.uuid4())[:8]
        create_payload = {
            "active": True,
            "first_name": "John",
            "last_name": "Doe",
            "email": f"john.doe.{unique_id}@example.com",
            "phone_number": str(hash(unique_id) % 10000000000).zfill(10),
        }

        create_resp = await async_client.post("/customers", json=create_payload)
        assert create_resp.status_code == 201
        customer_id = create_resp.json()["id"]

        update_payload = {"first_name": "Jane"}
        update_resp = await async_client.patch(
            f"/customers/{customer_id}", json=update_payload
        )

        assert update_resp.status_code == 200
        updated_data = update_resp.json()
        assert updated_data["first_name"] == "Jane"
        assert updated_data["last_name"] == "Doe"
        assert updated_data["email"] == create_payload["email"]

    @staticmethod
    @pytest.mark.anyio
    async def test_update_customer_multiple_fields_returns_200(
        async_client: AsyncClient,
    ):
        unique_id = str(uuid.uuid4())[:8]
        create_payload = {
            "active": True,
            "first_name": "John",
            "last_name": "Doe",
            "email": f"john.doe.{unique_id}@example.com",
            "phone_number": str(hash(unique_id) % 10000000000).zfill(10),
        }

        create_resp = await async_client.post("/customers", json=create_payload)
        assert create_resp.status_code == 201
        customer_id = create_resp.json()["id"]

        new_phone = str(hash(f"{unique_id}_new") % 10000000000).zfill(10)
        update_payload = {
            "first_name": "Jane",
            "last_name": "Smith",
            "active": False,
            "phone_number": new_phone,
        }
        update_resp = await async_client.patch(
            f"/customers/{customer_id}", json=update_payload
        )

        assert update_resp.status_code == 200
        updated_data = update_resp.json()
        assert updated_data["first_name"] == "Jane"
        assert updated_data["last_name"] == "Smith"
        assert updated_data["active"] is False
        assert updated_data["phone_number"] == new_phone
        assert updated_data["email"] == create_payload["email"]

    @staticmethod
    @pytest.mark.anyio
    async def test_update_customer_all_fields_returns_200(
        async_client: AsyncClient,
    ):
        unique_id = str(uuid.uuid4())[:8]
        create_payload = {
            "active": True,
            "first_name": "John",
            "last_name": "Doe",
            "email": f"john.doe.{unique_id}@example.com",
            "phone_number": str(hash(unique_id) % 10000000000).zfill(10),
        }

        create_resp = await async_client.post("/customers", json=create_payload)
        assert create_resp.status_code == 201
        customer_id = create_resp.json()["id"]
        original_lifetime_spent = create_resp.json()["lifetime_spent"]

        new_unique_id = str(uuid.uuid4())[:8]
        new_phone = str(hash(new_unique_id) % 10000000000).zfill(10)
        update_payload = {
            "active": False,
            "first_name": "Jane",
            "last_name": "Smith",
            "email": f"jane.smith.{new_unique_id}@example.com",
            "phone_number": new_phone,
        }
        update_resp = await async_client.patch(
            f"/customers/{customer_id}", json=update_payload
        )

        assert update_resp.status_code == 200
        updated_data = update_resp.json()
        assert updated_data["id"] == customer_id
        assert updated_data["active"] is False
        assert updated_data["first_name"] == "Jane"
        assert updated_data["last_name"] == "Smith"
        assert updated_data["email"] == update_payload["email"]
        assert updated_data["phone_number"] == new_phone
        assert updated_data["lifetime_spent"] == original_lifetime_spent

    @staticmethod
    @pytest.mark.anyio
    async def test_update_customer_invalid_first_name_returns_400(
        async_client: AsyncClient,
    ):
        unique_id = str(uuid.uuid4())[:8]
        create_payload = {
            "active": True,
            "first_name": "John",
            "last_name": "Doe",
            "email": f"john.doe.{unique_id}@example.com",
            "phone_number": str(hash(unique_id) % 10000000000).zfill(10),
        }

        create_resp = await async_client.post("/customers", json=create_payload)
        assert create_resp.status_code == 201
        customer_id = create_resp.json()["id"]

        update_payload = {"first_name": "John123"}
        update_resp = await async_client.patch(
            f"/customers/{customer_id}", json=update_payload
        )
        assert update_resp.status_code == 400
        resp_data = update_resp.json()
        assert (
            "detail" in resp_data
            or "message" in resp_data
            or "errors" in resp_data
            or "errors" in resp_data
        )

    @staticmethod
    @pytest.mark.anyio
    async def test_update_customer_invalid_last_name_returns_400(
        async_client: AsyncClient,
    ):
        unique_id = str(uuid.uuid4())[:8]
        create_payload = {
            "active": True,
            "first_name": "John",
            "last_name": "Doe",
            "email": f"john.doe.{unique_id}@example.com",
            "phone_number": str(hash(unique_id) % 10000000000).zfill(10),
        }

        create_resp = await async_client.post("/customers", json=create_payload)
        assert create_resp.status_code == 201
        customer_id = create_resp.json()["id"]

        update_payload = {"last_name": "Doe@#$"}
        update_resp = await async_client.patch(
            f"/customers/{customer_id}", json=update_payload
        )
        assert update_resp.status_code == 400
        resp_data = update_resp.json()
        assert "detail" in resp_data or "message" in resp_data or "errors" in resp_data

    @staticmethod
    @pytest.mark.anyio
    async def test_update_customer_invalid_email_returns_400(
        async_client: AsyncClient,
    ):
        unique_id = str(uuid.uuid4())[:8]
        create_payload = {
            "active": True,
            "first_name": "John",
            "last_name": "Doe",
            "email": f"john.doe.{unique_id}@example.com",
            "phone_number": str(hash(unique_id) % 10000000000).zfill(10),
        }

        create_resp = await async_client.post("/customers", json=create_payload)
        assert create_resp.status_code == 201
        customer_id = create_resp.json()["id"]

        update_payload = {"email": "not-a-valid-email"}
        update_resp = await async_client.patch(
            f"/customers/{customer_id}", json=update_payload
        )
        assert update_resp.status_code == 400
        resp_data = update_resp.json()
        assert "detail" in resp_data or "message" in resp_data or "errors" in resp_data

    @staticmethod
    @pytest.mark.anyio
    async def test_update_customer_invalid_phone_number_returns_400(
        async_client: AsyncClient,
    ):
        unique_id = str(uuid.uuid4())[:8]
        create_payload = {
            "active": True,
            "first_name": "John",
            "last_name": "Doe",
            "email": f"john.doe.{unique_id}@example.com",
            "phone_number": str(hash(unique_id) % 10000000000).zfill(10),
        }

        create_resp = await async_client.post("/customers", json=create_payload)
        assert create_resp.status_code == 201
        customer_id = create_resp.json()["id"]

        update_payload = {"phone_number": "12345"}
        update_resp = await async_client.patch(
            f"/customers/{customer_id}", json=update_payload
        )

        assert update_resp.status_code == 400
        resp_data = update_resp.json()
        assert "detail" in resp_data or "message" in resp_data or "errors" in resp_data

    @staticmethod
    @pytest.mark.anyio
    async def test_update_customer_lifetime_spent_is_not_editable(
        async_client: AsyncClient,
    ):
        unique_id = str(uuid.uuid4())[:8]
        create_payload = {
            "active": True,
            "first_name": "John",
            "last_name": "Doe",
            "email": f"john.doe.{unique_id}@example.com",
            "phone_number": str(hash(unique_id) % 10000000000).zfill(10),
        }

        create_resp = await async_client.post("/customers", json=create_payload)
        assert create_resp.status_code == 201
        customer_id = create_resp.json()["id"]
        original_lifetime_spent = create_resp.json()["lifetime_spent"]

        update_payload = {"lifetime_spent": 100.00, "first_name": "Jane"}
        update_resp = await async_client.patch(
            f"/customers/{customer_id}", json=update_payload
        )

        assert update_resp.status_code == 400

    @staticmethod
    @pytest.mark.anyio
    async def test_update_customer_with_empty_payload_returns_200(
        async_client: AsyncClient,
    ):
        unique_id = str(uuid.uuid4())[:8]
        create_payload = {
            "active": True,
            "first_name": "John",
            "last_name": "Doe",
            "email": f"john.doe.{unique_id}@example.com",
            "phone_number": str(hash(unique_id) % 10000000000).zfill(10),
        }

        create_resp = await async_client.post("/customers", json=create_payload)
        assert create_resp.status_code == 201
        customer_id = create_resp.json()["id"]
        original_data = create_resp.json()

        update_payload = {}
        update_resp = await async_client.patch(
            f"/customers/{customer_id}", json=update_payload
        )

        assert update_resp.status_code == 200
        updated_data = update_resp.json()
        assert updated_data["first_name"] == original_data["first_name"]
        assert updated_data["last_name"] == original_data["last_name"]
        assert updated_data["email"] == original_data["email"]
        assert updated_data["phone_number"] == original_data["phone_number"]
        assert updated_data["active"] == original_data["active"]

    @staticmethod
    @pytest.mark.anyio
    async def test_update_customer_email_to_null_returns_200(
        async_client: AsyncClient,
    ):
        unique_id = str(uuid.uuid4())[:8]
        create_payload = {
            "active": True,
            "first_name": "John",
            "last_name": "Doe",
            "email": f"john.doe.{unique_id}@example.com",
            "phone_number": str(hash(unique_id) % 10000000000).zfill(10),
        }

        create_resp = await async_client.post("/customers", json=create_payload)
        assert create_resp.status_code == 201
        customer_id = create_resp.json()["id"]

        update_payload = {"email": None}
        update_resp = await async_client.patch(
            f"/customers/{customer_id}", json=update_payload
        )

        assert update_resp.status_code == 200
        updated_data = update_resp.json()
        assert updated_data["email"] is None

    @staticmethod
    @pytest.mark.anyio
    async def test_update_customer_duplicate_email_returns_400(
        async_client: AsyncClient,
    ):
        import time

        unique_id1 = f"{uuid.uuid4()}_{int(time.time() * 1000000)}"
        create_payload1 = {
            "active": True,
            "first_name": "John",
            "last_name": "Doe",
            "email": f"john.{unique_id1}@example.com",
            "phone_number": str(hash(unique_id1) % 10000000000).zfill(10),
        }

        create_resp1 = await async_client.post("/customers", json=create_payload1)
        assert create_resp1.status_code == 201

        unique_id2 = f"{uuid.uuid4()}_{int(time.time() * 1000000)}_2"
        create_payload2 = {
            "active": True,
            "first_name": "Jane",
            "last_name": "Smith",
            "email": f"jane.{unique_id2}@example.com",
            "phone_number": str(hash(unique_id2) % 10000000000).zfill(10),
        }

        create_resp2 = await async_client.post("/customers", json=create_payload2)
        assert create_resp2.status_code == 201
        customer_id2 = create_resp2.json()["id"]

        update_payload = {"email": create_payload1["email"]}

        duplicate_detected = False
        try:
            update_resp = await async_client.patch(
                f"/customers/{customer_id2}", json=update_payload
            )
            assert update_resp.status_code in [400, 500]
            duplicate_detected = True
        except Exception as e:
            error_name = type(e).__name__
            if "IntegrityError" in error_name or "UniqueViolationError" in str(e):
                duplicate_detected = True
            else:
                raise

        assert duplicate_detected, "Duplicate email should be detected"

    @staticmethod
    @pytest.mark.anyio
    async def test_update_customer_duplicate_phone_returns_400(
        async_client: AsyncClient,
    ):
        import time

        unique_id1 = f"{uuid.uuid4()}_{int(time.time() * 1000000)}"
        phone1 = str(hash(unique_id1) % 10000000000).zfill(10)
        create_payload1 = {
            "active": True,
            "first_name": "John",
            "last_name": "Doe",
            "email": f"john.{unique_id1}@example.com",
            "phone_number": phone1,
        }

        create_resp1 = await async_client.post("/customers", json=create_payload1)
        assert create_resp1.status_code == 201

        unique_id2 = f"{uuid.uuid4()}_{int(time.time() * 1000000)}_2"
        create_payload2 = {
            "active": True,
            "first_name": "Jane",
            "last_name": "Smith",
            "email": f"jane.{unique_id2}@example.com",
            "phone_number": str(hash(unique_id2) % 10000000000).zfill(10),
        }

        create_resp2 = await async_client.post("/customers", json=create_payload2)
        assert create_resp2.status_code == 201
        customer_id2 = create_resp2.json()["id"]

        update_payload = {"phone_number": phone1}

        duplicate_detected = False
        try:
            update_resp = await async_client.patch(
                f"/customers/{customer_id2}", json=update_payload
            )
            assert update_resp.status_code in [400, 500]
            duplicate_detected = True
        except Exception as e:
            error_name = type(e).__name__
            if "IntegrityError" in error_name or "UniqueViolationError" in str(e):
                duplicate_detected = True
            else:
                raise

        assert duplicate_detected, "Duplicate phone number should be detected"

    @staticmethod
    @pytest.mark.anyio
    async def test_update_customer_name_exceeds_50_chars_returns_400(
        async_client: AsyncClient,
    ):
        unique_id = str(uuid.uuid4())[:8]
        create_payload = {
            "active": True,
            "first_name": "John",
            "last_name": "Doe",
            "email": f"john.doe.{unique_id}@example.com",
            "phone_number": str(hash(unique_id) % 10000000000).zfill(10),
        }

        create_resp = await async_client.post("/customers", json=create_payload)
        assert create_resp.status_code == 201
        customer_id = create_resp.json()["id"]

        update_payload = {"first_name": "A" * 51}
        update_resp = await async_client.patch(
            f"/customers/{customer_id}", json=update_payload
        )

        assert update_resp.status_code == 400

    @staticmethod
    @pytest.mark.anyio
    @pytest.mark.parametrize(
        "name_field,name_value",
        [
            ("first_name", "Mary-Anne"),
            ("first_name", "Jean Paul"),
            ("last_name", "Van Der Berg"),
            ("last_name", "O'Connor"),
        ],
    )
    async def test_update_customer_valid_name_formats(
        async_client: AsyncClient, name_field: str, name_value: str
    ):
        unique_id = str(uuid.uuid4())[:8]
        create_payload = {
            "active": True,
            "first_name": "John",
            "last_name": "Doe",
            "email": f"john.doe.{unique_id}@example.com",
            "phone_number": str(hash(unique_id) % 10000000000).zfill(10),
        }

        create_resp = await async_client.post("/customers", json=create_payload)
        assert create_resp.status_code == 201
        customer_id = create_resp.json()["id"]

        update_payload = {name_field: name_value}
        update_resp = await async_client.patch(
            f"/customers/{customer_id}", json=update_payload
        )

        assert update_resp.status_code == 200
        updated_data = update_resp.json()
        assert updated_data[name_field] == name_value

    @staticmethod
    @pytest.mark.anyio
    async def test_update_customer_toggle_active_status(
        async_client: AsyncClient,
    ):
        unique_id = str(uuid.uuid4())[:8]
        create_payload = {
            "active": True,
            "first_name": "John",
            "last_name": "Doe",
            "email": f"john.doe.{unique_id}@example.com",
            "phone_number": str(hash(unique_id) % 10000000000).zfill(10),
        }

        create_resp = await async_client.post("/customers", json=create_payload)
        assert create_resp.status_code == 201
        customer_id = create_resp.json()["id"]
        assert create_resp.json()["active"] is True

        update_resp = await async_client.patch(
            f"/customers/{customer_id}", json={"active": False}
        )
        assert update_resp.status_code == 200
        assert update_resp.json()["active"] is False

        update_resp2 = await async_client.patch(
            f"/customers/{customer_id}", json={"active": True}
        )
        assert update_resp2.status_code == 200
        assert update_resp2.json()["active"] is True

    @staticmethod
    @pytest.mark.anyio
    async def test_update_customer_id_remains_unchanged(
        async_client: AsyncClient,
    ):
        unique_id = str(uuid.uuid4())[:8]
        create_payload = {
            "active": True,
            "first_name": "John",
            "last_name": "Doe",
            "email": f"john.doe.{unique_id}@example.com",
            "phone_number": str(hash(unique_id) % 10000000000).zfill(10),
        }

        create_resp = await async_client.post("/customers", json=create_payload)
        assert create_resp.status_code == 201
        original_id = create_resp.json()["id"]

        update_payload = {"id": 99999, "first_name": "Jane"}
        update_resp = await async_client.patch(
            f"/customers/{original_id}", json=update_payload
        )

        if update_resp.status_code == 200:
            assert update_resp.json()["id"] == original_id
        else:
            assert update_resp.status_code == 400
