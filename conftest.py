import uuid
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app, get_db
from app.database import Base

SQLALCHEMY_DATABASE_URL = "sqlite://"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(autouse=True)
def setup_database():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def valid_register_payload():
    def _factory(email: str | None = None, phone: str | None = None) -> dict:
        suffix = uuid.uuid4().hex[:8]
        return {
            "email": email or f"marcin.{suffix}@dino-test.pl",
            "password": "HasloTestowe123!",
            "phone_number": phone or f"+4850{uuid.uuid4().int % 10**7:07d}",
            "first_name": "Marcin",
            "terms_accepted": True,
            "privacy_policy_accepted": True,
            "marketing_push": True,
            "marketing_sms": False,
        }
    return _factory
