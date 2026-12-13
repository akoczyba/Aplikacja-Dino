def test_login_success_returns_token_and_card(client, valid_register_payload):
    payload = valid_register_payload()
    client.post("/auth/register", json=payload)

    response = client.post(
        "/auth/login",
        json={"email": payload["email"], "password": payload["password"]},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["success"] is True
    assert body["data"]["token"]["access_token"]
    assert body["data"]["user"]["email"] == payload["email"]
    assert body["data"]["user"]["loyalty_card"]["card_number"].startswith("290")


def test_login_wrong_password_returns_401(client, valid_register_payload):
    payload = valid_register_payload()
    client.post("/auth/register", json=payload)

    response = client.post(
        "/auth/login",
        json={"email": payload["email"], "password": "ZleHaslo999!"},
    )

    assert response.status_code == 401
    body = response.json()
    assert body["success"] is False
    assert body["error_code"] == "HTTP_401"
    assert body["message"] == "Nieprawidłowy adres e-mail lub hasło."
