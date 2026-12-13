def test_register_success_creates_user_and_loyalty_card(client, valid_register_payload):
    payload = valid_register_payload()
    response = client.post("/auth/register", json=payload)

    assert response.status_code == 201
    body = response.json()
    assert body["success"] is True
    assert body["message"] == "Konto zostało utworzone pomyślnie."

    data = body["data"]
    assert data["token"]["token_type"] == "bearer"
    assert data["token"]["expires_in"] == 3600
    assert isinstance(data["token"]["access_token"], str) and len(data["token"]["access_token"]) > 0

    user = data["user"]
    assert user["email"] == payload["email"]
    assert user["first_name"] == "Marcin"
    assert "password_hash" not in user

    card = user["loyalty_card"]
    assert card["card_number"].startswith("290")
    assert len(card["card_number"]) == 13
    assert card["card_number"].isdigit()
    assert card["points_balance"] == 0
    assert card["barcode_format"] == "EAN13"

    assert user["consents"] == {
        "terms_accepted": True,
        "privacy_policy_accepted": True,
        "marketing_push": True,
        "marketing_sms": False,
    }


def test_register_missing_required_consents_returns_400(client, valid_register_payload):
    payload = valid_register_payload()
    payload["terms_accepted"] = False

    response = client.post("/auth/register", json=payload)

    assert response.status_code == 400
    body = response.json()
    assert body["success"] is False
    assert body["error_code"] == "HTTP_400"
    assert body["data"] is None


def test_register_duplicate_email_returns_409(client, valid_register_payload):
    payload = valid_register_payload(email="duplikat@dino-test.pl")
    first = client.post("/auth/register", json=payload)
    assert first.status_code == 201

    second_payload = valid_register_payload(email="duplikat@dino-test.pl")
    second = client.post("/auth/register", json=second_payload)

    assert second.status_code == 409
    body = second.json()
    assert body["success"] is False
    assert body["error_code"] == "HTTP_409"


def test_register_validation_error_returns_422_with_field_errors(client, valid_register_payload):
    payload = valid_register_payload(email="niepoprawny-email")
    payload["password"] = "krotkie"

    response = client.post("/auth/register", json=payload)

    assert response.status_code == 422
    body = response.json()
    assert body["success"] is False
    assert body["error_code"] == "VALIDATION_ERROR"
    assert "field_errors" in body
    assert "email" in body["field_errors"]
    assert "password" in body["field_errors"]
