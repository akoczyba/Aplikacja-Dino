"""
QA-4: testy API katalogu promocji (EPIC-04 / US-06) oraz gazetki promocyjnej (EPIC-03 / US-05).
Identyfikatory TC odpowiadają plikom w QA-Lucjan/przypadki-testowe/.
"""

from datetime import timedelta

from conftest import TODAY


# --- US-06: GET /promotions ---------------------------------------------------


def test_tc_us06_001_lists_only_active_and_currently_valid_promotions(client, make_promotion):
    """TC-US06-001: domyślnie zwracane są tylko aktywne promocje ważne dzisiaj."""
    make_promotion(title="Ser zolty Gouda")
    make_promotion(title="Promocja wygasla", valid_to=TODAY - timedelta(days=1))
    make_promotion(title="Promocja przyszla", valid_from=TODAY + timedelta(days=1))
    make_promotion(title="Promocja wylaczona", is_active=False)

    response = client.get("/promotions")

    assert response.status_code == 200
    body = response.json()
    assert body["success"] is True
    assert body["message"] == "Pobrano listę promocji."
    assert [p["title"] for p in body["data"]] == ["Ser zolty Gouda"]


def test_tc_us06_001_promotion_contract_fields(client, make_promotion):
    """TC-US06-001: każda promocja ma komplet pól wymaganych przez frontend."""
    make_promotion()

    promo = client.get("/promotions").json()["data"][0]

    assert set(promo) == {
        "id", "title", "description", "category", "regular_price", "promo_price",
        "discount_label", "unit", "image_url", "requires_app_card", "valid_from", "valid_to",
    }
    assert float(promo["promo_price"]) == 2.79
    assert float(promo["regular_price"]) == 3.99
    assert float(promo["promo_price"]) < float(promo["regular_price"])


def test_tc_us06_001_promotion_valid_on_boundary_days(client, make_promotion):
    """TC-US06-001: promocja jest widoczna w pierwszym i ostatnim dniu ważności."""
    make_promotion(title="Startuje dzisiaj", valid_from=TODAY)
    make_promotion(title="Konczy sie dzisiaj", valid_to=TODAY)

    titles = {p["title"] for p in client.get("/promotions").json()["data"]}

    assert titles == {"Startuje dzisiaj", "Konczy sie dzisiaj"}


def test_tc_us06_002_only_valid_false_includes_expired_but_not_inactive(client, make_promotion):
    """TC-US06-002: only_valid=false pokazuje także promocje spoza terminu, ale nie wyłączone."""
    make_promotion(title="Aktualna")
    make_promotion(title="Wygasla", valid_to=TODAY - timedelta(days=3))
    make_promotion(title="Wylaczona", is_active=False)

    response = client.get("/promotions", params={"only_valid": "false"})

    assert response.status_code == 200
    assert {p["title"] for p in response.json()["data"]} == {"Aktualna", "Wygasla"}


def test_tc_us06_003_filter_by_category_is_case_insensitive(client, make_promotion):
    """TC-US06-003: filtr kategorii ignoruje wielkość liter i białe znaki."""
    make_promotion(title="Jogurt naturalny", category="Nabial")
    make_promotion(title="Chleb wiejski", category="Pieczywo")

    response = client.get("/promotions", params={"category": "  nabial "})

    assert response.status_code == 200
    assert [p["title"] for p in response.json()["data"]] == ["Jogurt naturalny"]


def test_tc_us06_003_unknown_category_returns_empty_list(client, make_promotion):
    """TC-US06-003: nieistniejąca kategoria daje pustą listę, a nie błąd."""
    make_promotion()

    response = client.get("/promotions", params={"category": "Elektronika"})

    assert response.status_code == 200
    assert response.json()["data"] == []


def test_tc_us06_004_search_matches_title_and_description(client, make_promotion):
    """TC-US06-004: wyszukiwanie przeszukuje tytuł i opis, bez rozróżniania wielkości liter."""
    make_promotion(title="Kawa mielona", description="Arabica 500 g", category="Napoje")
    make_promotion(title="Herbata czarna", description="Ekspresowa, 100 torebek", category="Napoje")
    make_promotion(title="Maslo extra", description="82% tluszczu", category="Nabial")

    by_title = client.get("/promotions", params={"search": "KAWA"}).json()["data"]
    by_description = client.get("/promotions", params={"search": "torebek"}).json()["data"]

    assert [p["title"] for p in by_title] == ["Kawa mielona"]
    assert [p["title"] for p in by_description] == ["Herbata czarna"]


def test_tc_us06_004_search_and_category_are_combined(client, make_promotion):
    """TC-US06-004: wyszukiwanie i kategoria działają łącznie (AND)."""
    make_promotion(title="Sok jablkowy", category="Napoje")
    make_promotion(title="Jablka Ligol", category="Owoce")

    response = client.get("/promotions", params={"search": "jablk", "category": "Owoce"})

    assert [p["title"] for p in response.json()["data"]] == ["Jablka Ligol"]


def test_tc_us06_005_promotions_sorted_by_category_then_title(client, make_promotion):
    """TC-US06-005: wyniki są posortowane po kategorii, a potem po nazwie."""
    make_promotion(title="Ser", category="Nabial")
    make_promotion(title="Bulki", category="Pieczywo")
    make_promotion(title="Jogurt", category="Nabial")

    titles = [p["title"] for p in client.get("/promotions").json()["data"]]

    assert titles == ["Jogurt", "Ser", "Bulki"]


def test_tc_us06_006_categories_are_distinct_sorted_and_skip_inactive(client, make_promotion):
    """TC-US06-006: lista kategorii jest unikalna, posortowana i pomija wyłączone promocje."""
    make_promotion(category="Pieczywo")
    make_promotion(category="Nabial")
    make_promotion(category="Nabial", title="Drugi nabial")
    make_promotion(category="Chemia", is_active=False)

    response = client.get("/promotions/categories")

    assert response.status_code == 200
    body = response.json()
    assert body["message"] == "Pobrano kategorie promocji."
    assert body["data"] == ["Nabial", "Pieczywo"]


def test_tc_us06_006_categories_empty_when_no_promotions(client):
    """TC-US06-006: brak promocji w bazie to pusta lista kategorii."""
    response = client.get("/promotions/categories")

    assert response.status_code == 200
    assert response.json()["data"] == []


def test_tc_us06_007_promotions_are_public(client, make_promotion):
    """TC-US06-007: katalog promocji i kategorie są dostępne bez logowania."""
    make_promotion()

    assert client.get("/promotions").status_code == 200
    assert client.get("/promotions/categories").status_code == 200


def test_tc_us06_008_invalid_only_valid_param_returns_validation_error(client):
    """TC-US06-008: niepoprawna wartość only_valid kończy się błędem 422 w formacie frontendu."""
    response = client.get("/promotions", params={"only_valid": "moze"})

    assert response.status_code == 422
    body = response.json()
    assert body["success"] is False
    assert body["error_code"] == "VALIDATION_ERROR"
    assert "only_valid" in body["field_errors"]


# --- US-05: GET /leaflet/current ----------------------------------------------


def test_tc_us05_001_current_leaflet_with_pages_in_order(client, make_leaflet):
    """TC-US05-001: aktualna gazetka zwraca strony posortowane po numerze i ich liczbę."""
    make_leaflet(pages=4, title="Gazetka 14-20 grudnia")

    response = client.get("/leaflet/current")

    assert response.status_code == 200
    body = response.json()
    assert body["success"] is True
    assert body["message"] == "Pobrano aktualną gazetkę promocyjną."
    data = body["data"]
    assert data["title"] == "Gazetka 14-20 grudnia"
    assert data["total_pages"] == 4
    assert [page["page_number"] for page in data["pages"]] == [1, 2, 3, 4]
    assert data["pages"][0]["image_url"].endswith("/1.jpg")


def test_tc_us05_002_no_current_leaflet_returns_404(client, make_leaflet):
    """TC-US05-002: gdy żadna gazetka nie jest aktualna, API zwraca 404 z komunikatem po polsku."""
    make_leaflet(is_current=False)

    response = client.get("/leaflet/current")

    assert response.status_code == 404
    body = response.json()
    assert body["success"] is False
    assert body["error_code"] == "HTTP_404"
    assert body["message"] == "Brak aktywnej gazetki promocyjnej."
    assert body["data"] is None


def test_tc_us05_003_newest_current_leaflet_wins(client, make_leaflet):
    """TC-US05-003: przy kilku aktualnych gazetkach zwracana jest ta z najpóźniejszą datą startu."""
    make_leaflet(title="Starsza", valid_from=TODAY - timedelta(days=7))
    make_leaflet(title="Nowsza", valid_from=TODAY)

    response = client.get("/leaflet/current")

    assert response.json()["data"]["title"] == "Nowsza"


def test_tc_us05_004_leaflet_without_pages(client, make_leaflet):
    """TC-US05-004: gazetka bez stron zwraca total_pages = 0 i pustą listę."""
    make_leaflet(pages=0)

    data = client.get("/leaflet/current").json()["data"]

    assert data["total_pages"] == 0
    assert data["pages"] == []
