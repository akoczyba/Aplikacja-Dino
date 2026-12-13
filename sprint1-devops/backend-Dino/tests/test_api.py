from fastapi.testclient import TestClient
import pytest

from app.database import Base, engine
from app.main import app


@pytest.fixture(autouse=True)
def reset_database():
    """Czyści i odtwarza tabele przed każdym testem, zapewniając pełną izolację."""
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield


client = TestClient(app)

VALID_USER = {
    "email": "jan.kowalski@example.com",
    "password": "BezpieczneHaslo123",
    "phone_number": "+48123456789",
    "first_name": "Jan",
    "terms_accepted": True,
    "privacy_policy_accepted": True,
    "marketing_push": True,
    "marketing_sms": False,
}


def test_register_user_success():
    response = client.post("/auth/register", json=VALID_USER)
    assert response.status_code == 201
    body = response.json()
    assert body["success"] is True
    assert body["data"]["user"]["email"] == VALID_USER["email"]
    assert "access_token" in body["data"]["token"]
    assert body["data"]["user"]["loyalty_card"]["points_balance"] == 0


def test_register_missing_consents_returns_400():
    payload = {**VALID_USER, "terms_accepted": False}
    response = client.post("/auth/register", json=payload)
    assert response.status_code == 400
    assert response.json()["error_code"] == "HTTP_400"


def test_register_duplicate_email_and_phone_returns_409():
    client.post("/auth/register", json=VALID_USER)

    dup_email = client.post("/auth/register", json=VALID_USER)
    assert dup_email.status_code == 409

    dup_phone = client.post(
        "/auth/register", json={**VALID_USER, "email": "inny@example.com"}
    )
    assert dup_phone.status_code == 409


def test_register_validation_error_returns_422():
    response = client.post(
        "/auth/register", json={**VALID_USER, "email": "zly-email", "password": "123"}
    )
    assert response.status_code == 422
    assert response.json()["error_code"] == "VALIDATION_ERROR"
    assert "email" in response.json()["field_errors"]


def test_login_success_and_invalid_credentials():
    client.post("/auth/register", json=VALID_USER)

    ok_res = client.post(
        "/auth/login",
        json={"email": VALID_USER["email"], "password": VALID_USER["password"]},
    )
    assert ok_res.status_code == 200
    assert "access_token" in ok_res.json()["data"]["token"]

    bad_res = client.post(
        "/auth/login",
        json={"email": VALID_USER["email"], "password": "ZleHaslo999"},
    )
    assert bad_res.status_code == 401


def test_get_profile_and_update_consents():
    reg_res = client.post("/auth/register", json=VALID_USER)
    token = reg_res.json()["data"]["token"]["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    me_res = client.get("/users/me", headers=headers)
    assert me_res.status_code == 200
    assert me_res.json()["data"]["first_name"] == "Jan"

    patch_res = client.patch(
        "/users/me/consents",
        json={"marketing_push": False, "marketing_sms": True},
        headers=headers,
    )
    assert patch_res.status_code == 200
    assert patch_res.json()["data"]["marketing_push"] is False
    assert patch_res.json()["data"]["marketing_sms"] is True


def test_unauthorized_access_returns_401():
    res = client.get("/users/me", headers={"Authorization": "Bearer niepoprawny.token"})
    assert res.status_code == 401