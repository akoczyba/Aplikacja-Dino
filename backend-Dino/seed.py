import json
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

from app import models
from app.database import SessionLocal, engine

SEED_FILE = Path(__file__).resolve().parent / "seed_data.json"


def run_seed(seed_path: Path = SEED_FILE) -> None:
    if not seed_path.exists():
        print(f"[BŁĄD] Nie znaleziono pliku z danymi: {seed_path}")
        sys.exit(1)

    models.Base.metadata.create_all(bind=engine)

    with seed_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    db = SessionLocal()
    try:
        stores_inserted = 0
        stores_updated = 0
        for item in data.get("stores", []):
            existing_store = (
                db.query(models.Store)
                .filter(models.Store.store_code == item["store_code"])
                .first()
            )
            if existing_store:
                existing_store.name = item["name"]
                existing_store.city = item["city"]
                existing_store.address = item["address"]
                existing_store.postal_code = item["postal_code"]
                existing_store.opening_hours = item.get(
                    "opening_hours", "06:00 - 22:30"
                )
                existing_store.latitude = (
                    Decimal(str(item["latitude"]))
                    if item.get("latitude") is not None
                    else None
                )
                existing_store.longitude = (
                    Decimal(str(item["longitude"]))
                    if item.get("longitude") is not None
                    else None
                )
                existing_store.is_active = True
                stores_updated += 1
            else:
                db.add(
                    models.Store(
                        store_code=item["store_code"],
                        name=item["name"],
                        city=item["city"],
                        address=item["address"],
                        postal_code=item["postal_code"],
                        opening_hours=item.get("opening_hours", "06:00 - 22:30"),
                        latitude=(
                            Decimal(str(item["latitude"]))
                            if item.get("latitude") is not None
                            else None
                        ),
                        longitude=(
                            Decimal(str(item["longitude"]))
                            if item.get("longitude") is not None
                            else None
                        ),
                        is_active=True,
                    )
                )
                stores_inserted += 1

        promos_inserted = 0
        promos_updated = 0
        for item in data.get("promotions", []):
            valid_from = date.fromisoformat(item["valid_from"])
            valid_to = date.fromisoformat(item["valid_to"])

            existing_promo = (
                db.query(models.Promotion)
                .filter(
                    models.Promotion.title == item["title"],
                    models.Promotion.valid_from == valid_from,
                )
                .first()
            )
            if existing_promo:
                existing_promo.description = item.get("description")
                existing_promo.category = item["category"]
                existing_promo.regular_price = Decimal(str(item["regular_price"]))
                existing_promo.promo_price = Decimal(str(item["promo_price"]))
                existing_promo.discount_label = item.get("discount_label")
                existing_promo.unit = item.get("unit", "szt.")
                existing_promo.image_url = item.get("image_url")
                existing_promo.requires_app_card = bool(
                    item.get("requires_app_card", False)
                )
                existing_promo.valid_to = valid_to
                existing_promo.is_active = True
                promos_updated += 1
            else:
                db.add(
                    models.Promotion(
                        title=item["title"],
                        description=item.get("description"),
                        category=item["category"],
                        regular_price=Decimal(str(item["regular_price"])),
                        promo_price=Decimal(str(item["promo_price"])),
                        discount_label=item.get("discount_label"),
                        unit=item.get("unit", "szt."),
                        image_url=item.get("image_url"),
                        requires_app_card=bool(item.get("requires_app_card", False)),
                        valid_from=valid_from,
                        valid_to=valid_to,
                        is_active=True,
                    )
                )
                promos_inserted += 1

        leaflet_data = data.get("leaflet")
        pages_count = 0
        if leaflet_data:
            valid_from = date.fromisoformat(leaflet_data["valid_from"])
            valid_to = date.fromisoformat(leaflet_data["valid_to"])

            if leaflet_data.get("is_current", True):
                db.query(models.Leaflet).update({"is_current": False})

            leaflet = (
                db.query(models.Leaflet)
                .filter(models.Leaflet.title == leaflet_data["title"])
                .first()
            )
            if leaflet:
                leaflet.valid_from = valid_from
                leaflet.valid_to = valid_to
                leaflet.cover_image_url = leaflet_data.get("cover_image_url")
                leaflet.is_current = bool(leaflet_data.get("is_current", True))
                leaflet.pages.clear()
                db.flush()
            else:
                leaflet = models.Leaflet(
                    title=leaflet_data["title"],
                    valid_from=valid_from,
                    valid_to=valid_to,
                    cover_image_url=leaflet_data.get("cover_image_url"),
                    is_current=bool(leaflet_data.get("is_current", True)),
                )
                db.add(leaflet)
                db.flush()

            for page in leaflet_data.get("pages", []):
                db.add(
                    models.LeafletPage(
                        leaflet_id=leaflet.id,
                        page_number=page["page_number"],
                        image_url=page["image_url"],
                        title=page.get("title"),
                    )
                )
                pages_count += 1

        db.commit()
        print(
            f"[OK] Zasilanie bazy zakończone:\n"
            f"  - Sklepy: dodano {stores_inserted}, zaktualizowano {stores_updated}\n"
            f"  - Promocje: dodano {promos_inserted}, zaktualizowano {promos_updated}\n"
            f"  - Gazetka: zapisano {pages_count} stron"
        )
    except Exception as exc:
        db.rollback()
        print(f"[BŁĄD] Nie udało się zasilić bazy danych: {exc}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    run_seed()
