"""
QA-4: testy API mobilnej listy zakupów (EPIC-05).

Podział zgodny z Product Backlogiem:
- US-07 Ręczne dodawanie (oraz podgląd, edycja i usuwanie pozycji),
- US-08 Dodawanie z promocji,
- US-09 Odznaczanie kupionych.

Identyfikatory TC odpowiadają plikom w QA-Lucjan/przypadki-testowe/.
"""

import uuid
from decimal import Decimal

import pytest


def _add(client, headers, **payload):
    response = client.post("/shopping-list", json=payload, headers=headers)
    assert response.status_code == 201, response.text
    return response.json()["data"]


def _mark_purchased(client, headers, item_id, value=True):
    return client.patch(f"/shopping-list/{item_id}", json={"is_purchased": value}, headers=headers)


# =====================================================================
# US-07: Ręczne dodawanie (podgląd, dodawanie, edycja, usuwanie)
# =====================================================================


@pytest.mark.parametrize(
    "method, path",
    [
        ("get", "/shopping-list"),
        ("post", "/shopping-list"),
        ("patch", f"/shopping-list/{uuid.uuid4()}"),
        ("delete", f"/shopping-list/{uuid.uuid4()}"),
        ("delete", "/shopping-list/purchased"),
    ],
)
def test_tc_us07_001_shopping_list_requires_authentication(client, method, path):
    """TC-US07-001: każdy endpoint listy zakupów bez tokena zwraca 401."""
    response = client.request(method, path, json={"name": "Mleko"})

    assert response.status_code == 401
    assert response.json()["success"] is False


def test_tc_us07_001_invalid_token_returns_401(client):
    """TC-US07-001: niepoprawny token JWT zwraca 401 z komunikatem o sesji."""
    response = client.get("/shopping-list", headers={"Authorization": "Bearer to-nie-jest-jwt"})

    assert response.status_code == 401
    assert response.json()["message"] == "Sesja wygasła lub token jest nieprawidłowy."


def test_tc_us07_002_new_user_has_empty_list(client, auth_headers):
    """TC-US07-002: nowy użytkownik ma pustą listę i zerowe podsumowanie."""
    response = client.get("/shopping-list", headers=auth_headers)

    assert response.status_code == 200
    data = response.json()["data"]
    assert data["items"] == []
    assert data["total_items"] == 0
    assert data["purchased_items"] == 0
    assert data["remaining_items"] == 0
    assert Decimal(str(data["estimated_total"])) == Decimal("0")


def test_tc_us07_003_add_manual_item_with_defaults(client, auth_headers):
    """TC-US07-003: ręcznie dodany produkt dostaje domyślną ilość 1 i jednostkę 'szt.'."""
    response = client.post("/shopping-list", json={"name": "  Chleb tostowy  "}, headers=auth_headers)

    assert response.status_code == 201
    body = response.json()
    assert body["message"] == "Dodano produkt do listy zakupów."
    item = body["data"]
    assert item["name"] == "Chleb tostowy"
    assert item["quantity"] == 1
    assert item["unit"] == "szt."
    assert item["is_purchased"] is False
    assert item["promotion_id"] is None
    assert item["estimated_price"] is None
    uuid.UUID(item["id"])


def test_tc_us07_003_added_item_is_visible_on_list(client, auth_headers):
    """TC-US07-003: dodany produkt pojawia się na liście użytkownika."""
    created = _add(client, auth_headers, name="Jablka", quantity=2, unit="kg", estimated_price="3.50")

    data = client.get("/shopping-list", headers=auth_headers).json()["data"]

    assert [item["id"] for item in data["items"]] == [created["id"]]
    assert data["items"][0]["unit"] == "kg"
    assert data["total_items"] == 1


@pytest.mark.parametrize(
    "payload, field",
    [
        ({}, "body"),
        ({"name": "   "}, "body"),
        ({"name": "Mleko", "quantity": 0}, "quantity"),
        ({"name": "Mleko", "quantity": -3}, "quantity"),
        ({"name": "Mleko", "estimated_price": "-1.00"}, "estimated_price"),
        ({"name": "x" * 201}, "name"),
        ({"name": "Mleko", "promotion_id": "nie-uuid"}, "promotion_id"),
    ],
)
def test_tc_us07_004_invalid_item_payload_returns_422(client, auth_headers, payload, field):
    """TC-US07-004: niepoprawne dane produktu kończą się 422 ze wskazaniem błędnego pola."""
    response = client.post("/shopping-list", json=payload, headers=auth_headers)

    assert response.status_code == 422
    body = response.json()
    assert body["error_code"] == "VALIDATION_ERROR"
    assert field in body["field_errors"]


def test_tc_us07_005_users_see_only_their_own_list(client, auth_headers, other_auth_headers):
    """TC-US07-005: użytkownik nie widzi produktów z listy innego użytkownika."""
    _add(client, auth_headers, name="Produkt Marcina")

    other = client.get("/shopping-list", headers=other_auth_headers).json()["data"]

    assert other["items"] == []
    assert other["total_items"] == 0


def test_tc_us07_006_partial_update_changes_only_sent_fields(client, auth_headers):
    """TC-US07-006: PATCH zmienia tylko przesłane pola, pozostałe zostają bez zmian."""
    item = _add(client, auth_headers, name="Mleko", quantity=1, unit="szt.", estimated_price="2.79")

    response = client.patch(
        f"/shopping-list/{item['id']}",
        json={"name": "  Mleko bez laktozy ", "quantity": 3, "unit": "l"},
        headers=auth_headers,
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Zaktualizowano pozycję na liście zakupów."
    updated = response.json()["data"]
    assert updated["name"] == "Mleko bez laktozy"
    assert updated["quantity"] == 3
    assert updated["unit"] == "l"
    assert updated["is_purchased"] is False
    assert Decimal(str(updated["estimated_price"])) == Decimal("2.79")


def test_tc_us07_007_update_with_invalid_quantity_returns_422(client, auth_headers):
    """TC-US07-007: ilość 0 przy edycji zwraca 422 i nie zmienia pozycji."""
    item = _add(client, auth_headers, name="Mleko", quantity=2)

    response = client.patch(f"/shopping-list/{item['id']}", json={"quantity": 0}, headers=auth_headers)

    assert response.status_code == 422
    assert "quantity" in response.json()["field_errors"]
    items = client.get("/shopping-list", headers=auth_headers).json()["data"]["items"]
    assert items[0]["quantity"] == 2


def test_tc_us07_008_update_unknown_item_returns_404(client, auth_headers):
    """TC-US07-008: edycja nieistniejącej pozycji zwraca 404."""
    response = client.patch(
        f"/shopping-list/{uuid.uuid4()}", json={"quantity": 2}, headers=auth_headers
    )

    assert response.status_code == 404
    assert response.json()["message"] == "Pozycja na liście zakupów nie została znaleziona."


def test_tc_us07_009_cannot_update_other_users_item(client, auth_headers, other_auth_headers):
    """TC-US07-009: użytkownik nie może edytować pozycji innego użytkownika (404, brak zmian)."""
    item = _add(client, auth_headers, name="Produkt Marcina")

    response = client.patch(
        f"/shopping-list/{item['id']}", json={"name": "Przejete"}, headers=other_auth_headers
    )

    assert response.status_code == 404
    items = client.get("/shopping-list", headers=auth_headers).json()["data"]["items"]
    assert items[0]["name"] == "Produkt Marcina"


def test_tc_us07_010_malformed_item_id_returns_422(client, auth_headers):
    """TC-US07-010: identyfikator pozycji, który nie jest UUID, zwraca 422."""
    response = client.patch("/shopping-list/123", json={"quantity": 2}, headers=auth_headers)

    assert response.status_code == 422
    assert response.json()["error_code"] == "VALIDATION_ERROR"


def test_tc_us07_011_delete_single_item(client, auth_headers):
    """TC-US07-011: usunięcie pojedynczej pozycji zwraca jej id i znika ona z listy."""
    keep = _add(client, auth_headers, name="Zostaje")
    remove = _add(client, auth_headers, name="Do usuniecia")

    response = client.delete(f"/shopping-list/{remove['id']}", headers=auth_headers)

    assert response.status_code == 200
    body = response.json()
    assert body["message"] == "Usunięto produkt z listy zakupów."
    assert body["data"] == {"deleted_id": remove["id"]}
    items = client.get("/shopping-list", headers=auth_headers).json()["data"]["items"]
    assert [item["id"] for item in items] == [keep["id"]]


def test_tc_us07_012_delete_twice_returns_404(client, auth_headers):
    """TC-US07-012: ponowne usunięcie tej samej pozycji zwraca 404."""
    item = _add(client, auth_headers, name="Mleko")
    client.delete(f"/shopping-list/{item['id']}", headers=auth_headers)

    response = client.delete(f"/shopping-list/{item['id']}", headers=auth_headers)

    assert response.status_code == 404


def test_tc_us07_013_cannot_delete_other_users_item(client, auth_headers, other_auth_headers):
    """TC-US07-013: użytkownik nie może usunąć pozycji innego użytkownika."""
    item = _add(client, auth_headers, name="Produkt Marcina")

    response = client.delete(f"/shopping-list/{item['id']}", headers=other_auth_headers)

    assert response.status_code == 404
    assert client.get("/shopping-list", headers=auth_headers).json()["data"]["total_items"] == 1


# =====================================================================
# US-08: Dodawanie z promocji
# =====================================================================


def test_tc_us08_001_add_item_from_promotion_copies_promo_data(client, auth_headers, make_promotion):
    """TC-US08-001: produkt dodany z promocji przejmuje jej nazwę, jednostkę i cenę promocyjną."""
    promo = make_promotion(title="Ziemniaki 2,5 kg", unit="op.", promo_price=Decimal("5.99"))

    item = _add(client, auth_headers, promotion_id=str(promo.id), quantity=2)

    assert item["name"] == "Ziemniaki 2,5 kg"
    assert item["unit"] == "op."
    assert Decimal(str(item["estimated_price"])) == Decimal("5.99")
    assert item["promotion_id"] == str(promo.id)
    assert item["quantity"] == 2


def test_tc_us08_002_explicit_values_override_promotion(client, auth_headers, make_promotion):
    """TC-US08-002: nazwa, jednostka i cena podane przez użytkownika mają pierwszeństwo."""
    promo = make_promotion(title="Ser Gouda", unit="kg", promo_price=Decimal("19.99"))

    item = _add(
        client, auth_headers,
        promotion_id=str(promo.id), name="Ser do kanapek", unit="opak.", estimated_price="7.00",
    )

    assert item["name"] == "Ser do kanapek"
    assert item["unit"] == "opak."
    assert Decimal(str(item["estimated_price"])) == Decimal("7.00")
    assert item["promotion_id"] == str(promo.id)


def test_tc_us08_003_add_item_with_unknown_promotion_returns_404(client, auth_headers):
    """TC-US08-003: nieistniejąca promocja daje 404, a nic nie trafia na listę."""
    response = client.post(
        "/shopping-list", json={"promotion_id": str(uuid.uuid4())}, headers=auth_headers
    )

    assert response.status_code == 404
    assert response.json()["message"] == "Wybrana promocja nie istnieje."
    assert client.get("/shopping-list", headers=auth_headers).json()["data"]["total_items"] == 0


# =====================================================================
# US-09: Odznaczanie kupionych
# =====================================================================


def test_tc_us09_001_mark_item_as_purchased_and_back(client, auth_headers):
    """TC-US09-001: produkt można oznaczyć jako kupiony i cofnąć oznaczenie."""
    item = _add(client, auth_headers, name="Jajka", quantity=10)

    marked = _mark_purchased(client, auth_headers, item["id"], True)
    unmarked = _mark_purchased(client, auth_headers, item["id"], False)

    assert marked.status_code == 200
    assert marked.json()["data"]["is_purchased"] is True
    assert unmarked.status_code == 200
    assert unmarked.json()["data"]["is_purchased"] is False


def test_tc_us09_002_purchased_items_listed_last(client, auth_headers):
    """TC-US09-002: produkty kupione są na końcu listy."""
    first = _add(client, auth_headers, name="Pierwszy")
    _add(client, auth_headers, name="Drugi")
    _add(client, auth_headers, name="Trzeci")
    _mark_purchased(client, auth_headers, first["id"])

    items = client.get("/shopping-list", headers=auth_headers).json()["data"]["items"]

    assert [item["is_purchased"] for item in items] == [False, False, True]
    assert items[-1]["id"] == first["id"]


def test_tc_us09_003_summary_counts_and_estimated_total(client, auth_headers):
    """TC-US09-003: podsumowanie liczy pozycje i szacuje koszt tylko niekupionych produktów."""
    _add(client, auth_headers, name="Mleko", quantity=2, estimated_price="2.79")
    _add(client, auth_headers, name="Maslo", quantity=1, estimated_price="6.49")
    _add(client, auth_headers, name="Sol")  # brak ceny -> liczona jako 0
    bought = _add(client, auth_headers, name="Kawa", quantity=1, estimated_price="20.00")
    _mark_purchased(client, auth_headers, bought["id"])

    data = client.get("/shopping-list", headers=auth_headers).json()["data"]

    assert data["total_items"] == 4
    assert data["purchased_items"] == 1
    assert data["remaining_items"] == 3
    assert Decimal(str(data["estimated_total"])) == Decimal("12.07")


def test_tc_us09_004_clear_purchased_removes_only_purchased(client, auth_headers):
    """TC-US09-004: 'wyczyść kupione' usuwa tylko kupione produkty i zwraca ich liczbę."""
    keep = _add(client, auth_headers, name="Niekupione")
    for name in ("Kupione 1", "Kupione 2"):
        item = _add(client, auth_headers, name=name)
        _mark_purchased(client, auth_headers, item["id"])

    response = client.delete("/shopping-list/purchased", headers=auth_headers)

    assert response.status_code == 200
    body = response.json()
    assert body["data"] == {"deleted_count": 2}
    assert body["message"] == "Usunięto kupione produkty (2)."
    items = client.get("/shopping-list", headers=auth_headers).json()["data"]["items"]
    assert [item["id"] for item in items] == [keep["id"]]


def test_tc_us09_005_clear_purchased_with_nothing_purchased(client, auth_headers):
    """TC-US09-005: gdy nic nie jest kupione, usuwane jest 0 pozycji, a lista zostaje."""
    _add(client, auth_headers, name="Mleko")

    response = client.delete("/shopping-list/purchased", headers=auth_headers)

    assert response.status_code == 200
    assert response.json()["data"] == {"deleted_count": 0}
    assert client.get("/shopping-list", headers=auth_headers).json()["data"]["total_items"] == 1


def test_tc_us09_006_clear_purchased_does_not_touch_other_users(client, auth_headers, other_auth_headers):
    """TC-US09-006: czyszczenie kupionych nie usuwa kupionych produktów innego użytkownika."""
    item = _add(client, auth_headers, name="Kupione Marcina")
    _mark_purchased(client, auth_headers, item["id"])

    response = client.delete("/shopping-list/purchased", headers=other_auth_headers)

    assert response.json()["data"] == {"deleted_count": 0}
    assert client.get("/shopping-list", headers=auth_headers).json()["data"]["purchased_items"] == 1
