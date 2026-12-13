import pytest


@pytest.mark.xfail(reason="Endpoint naliczania punktów nie jest jeszcze zaimplementowany w main.py")
def test_accrue_loyalty_points_increases_balance(client, valid_register_payload):
    payload = valid_register_payload()
    reg_data = client.post("/auth/register", json=payload).json()["data"]
    token = reg_data["token"]["access_token"]

    res = client.post(
        "/loyalty-card/points/demo",
        headers={"Authorization": f"Bearer {token}"},
        json={"points": 25},
    )
    assert res.status_code in {200, 201}

    me = client.get("/users/me", headers={"Authorization": f"Bearer {token}"}).json()
    assert me["data"]["loyalty_card"]["points_balance"] == 25
