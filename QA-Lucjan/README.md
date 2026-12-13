# QA-Lucjan – materiały testowe

**Zadanie QA-4:** przypadki testowe (TC) i testy API dla Promocji, Gazetki oraz Listy Zakupów. Wymagane pokrycie kodu: powyżej 70%.

## Struktura folderu

| Folder | Zawartość |
| :--- | :--- |
| `przypadki-testowe/` | 34 przypadki testowe w osobnych plikach, wg `przypadek-testowy-template.md`, w podfolderach per User Story (US-05 – US-09) |
| `testy-automatyczne/` | Testy API w Pytest (51 testów) oraz konfiguracja (`conftest.py`, `pytest.ini`, `requirements-dev.txt`) |
| `raporty-z-testow/` | Raporty wg `raport-z-testow.md`: osobny dla każdej User Story oraz raport zbiorczy `raport_zbiorczy_QA-4.md` |
| `zgloszenia-bledow/` | Zgłoszenia defektów wg `szablon-zgloszenie-buga.md` |

## Mapowanie User Stories (wg Product Backlogu)

| User Story | Epik | Endpointy | Plik testów |
| :--- | :--- | :--- | :--- |
| US-05 Przeglądanie stron gazetki | EPIC-03 | `GET /leaflet/current` | `test_promotions_api.py` |
| US-06 Siatka przecenionych artykułów | EPIC-04 | `GET /promotions`, `GET /promotions/categories` | `test_promotions_api.py` |
| US-07 Ręczne dodawanie | EPIC-05 | `GET/POST /shopping-list`, `PATCH/DELETE /shopping-list/{id}` | `test_shopping_list_api.py` |
| US-08 Dodawanie z promocji | EPIC-05 | `POST /shopping-list` z `promotion_id` | `test_shopping_list_api.py` |
| US-09 Odznaczanie kupionych | EPIC-05 | `PATCH /shopping-list/{id}` (`is_purchased`), `DELETE /shopping-list/purchased` | `test_shopping_list_api.py` |

Nazwa każdego testu zawiera ID przypadku testowego, np. `test_tc_us08_001_...` → `TC-US08-001`.

## Uruchomienie testów

Testy korzystają z bazy SQLite w pamięci, więc PostgreSQL ani Docker nie są potrzebne. Kod aplikacji jest importowany z `backend-Dino/app`.

```powershell
cd QA-Lucjan\testy-automatyczne
pip install -r requirements-dev.txt
pytest --cov=app --cov-report=term-missing
```

Oczekiwany wynik: `51 passed`, pokrycie `TOTAL` ok. 88%.
