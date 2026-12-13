"""
Wspólna konfiguracja testów API (QA-4): promocje, gazetka i lista zakupów.

Testy działają na bazie SQLite w pamięci, więc nie wymagają działającego PostgreSQL.
Zmienne środowiskowe muszą być ustawione PRZED importem `app.main`, bo moduł ten
przy imporcie wywołuje `create_all` na silniku z `DATABASE_URL`.

Testy leżą w QA-Lucjan/testy-automatyczne, a kod aplikacji w backend-Dino/app,
dlatego katalog backend-Dino jest dodawany do sys.path.
"""

import os
import sys
import uuid
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[2] / "backend-Dino"
sys.path.insert(0, str(BACKEND_DIR))

os.environ.setdefault("DATABASE_URL", "sqlite://")
os.environ.setdefault("JWT_SECRET_KEY", "klucz-testowy-qa-4-tylko-do-testow")

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.ext.compiler import compiles
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool


@compiles(JSONB, "sqlite")
def _jsonb_as_json_on_sqlite(type_, compiler, **kw):
    """SQLite nie zna typu JSONB (tabela receipts) – w testach mapujemy go na JSON."""
    return "JSON"


from app import models  # noqa: E402
from app.database import Base, get_db  # noqa: E402
from app.main import app  # noqa: E402

engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

TODAY = date.today()


def _override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture(autouse=True)
def setup_database():
    """Każdy test dostaje czystą bazę."""
    Base.metadata.create_all(bind=engine)
    app.dependency_overrides[get_db] = _override_get_db
    yield
    app.dependency_overrides.pop(get_db, None)
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def db_session():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


def _register(client) -> dict:
    suffix = uuid.uuid4().hex[:8]
    payload = {
        "email": f"marcin.{suffix}@dino-test.pl",
        "password": "HasloTestowe123!",
        "first_name": "Marcin",
        "terms_accepted": True,
        "privacy_policy_accepted": True,
    }
    response = client.post("/auth/register", json=payload)
    assert response.status_code == 201, response.text
    token = response.json()["data"]["token"]["access_token"]
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def auth_headers(client):
    """Nagłówek autoryzacji zarejestrowanego użytkownika (persona Marcin)."""
    return _register(client)


@pytest.fixture
def other_auth_headers(client):
    """Nagłówek autoryzacji drugiego, niezależnego użytkownika."""
    return _register(client)


@pytest.fixture
def make_promotion(db_session):
    """Fabryka promocji zapisywanych bezpośrednio w bazie testowej."""

    def _factory(**overrides) -> models.Promotion:
        data = {
            "title": "Mleko UHT 3,2% 1 l",
            "description": "Mleko krowie",
            "category": "Nabial",
            "regular_price": Decimal("3.99"),
            "promo_price": Decimal("2.79"),
            "discount_label": "-30%",
            "unit": "szt.",
            "requires_app_card": False,
            "valid_from": TODAY - timedelta(days=1),
            "valid_to": TODAY + timedelta(days=6),
            "is_active": True,
        }
        data.update(overrides)
        promotion = models.Promotion(**data)
        db_session.add(promotion)
        db_session.commit()
        db_session.refresh(promotion)
        return promotion

    return _factory


@pytest.fixture
def make_leaflet(db_session):
    """Fabryka gazetek z podaną liczbą stron (strony dodawane w odwrotnej kolejności)."""

    def _factory(pages: int = 3, **overrides) -> models.Leaflet:
        data = {
            "title": "Gazetka tygodniowa",
            "valid_from": TODAY - timedelta(days=1),
            "valid_to": TODAY + timedelta(days=6),
            "cover_image_url": "https://cdn.dino-test.pl/gazetka/okladka.jpg",
            "is_current": True,
        }
        data.update(overrides)
        leaflet = models.Leaflet(**data)
        db_session.add(leaflet)
        db_session.flush()
        for number in range(pages, 0, -1):
            db_session.add(
                models.LeafletPage(
                    leaflet_id=leaflet.id,
                    page_number=number,
                    image_url=f"https://cdn.dino-test.pl/gazetka/{number}.jpg",
                    title=f"Strona {number}",
                )
            )
        db_session.commit()
        db_session.refresh(leaflet)
        return leaflet

    return _factory
