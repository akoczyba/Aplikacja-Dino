def test_get_loyalty_card_via_users_me(client, valid_register_payload):
    payload = valid_register_payload()
    reg_data = client.post("/auth/register", json=payload).json()["data"]
    token = reg_data["token"]["access_token"]
    expected_card = reg_data["user"]["loyalty_card"]["card_number"]

    response = client.get(
        "/users/me",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["success"] is True
    card = body["data"]["loyalty_card"]
    assert card["card_number"] == expected_card
    assert len(card["card_number"]) == 13
    assert card["points_balance"] == 0
    assert card["barcode_format"] == "EAN13"


def test_get_users_me_without_token_returns_401(client):
    response = client.get("/users/me")
    assert response.status_code == 401
    body = response.json()
    assert body["success"] is False
    assert body["error_code"] == "HTTP_401"
