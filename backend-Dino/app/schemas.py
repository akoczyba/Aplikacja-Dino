from pydantic import BaseModel, EmailStr, Field, ConfigDict, model_validator
from typing import Optional, Generic, TypeVar, List
from uuid import UUID
from datetime import datetime, date
from decimal import Decimal

# Typ generyczny pozwalający opakować dowolne dane w standardową odpowiedź API
T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    """
    Ujednolicona koperta odpowiedzi JSON dla frontendu mobilnego.
    Każdy endpoint zwraca tę samą strukturę: success, message oraz data.
    """

    success: bool = True
    message: str
    data: Optional[T] = None


# --- SCHEMATY WEJŚCIOWE (Walidacja danych przychodzących z aplikacji mobilnej) ---


class UserCreate(BaseModel):
    """Dane wymagane podczas rejestracji nowego konta."""

    email: EmailStr  # Automatyczna walidacja formatu e-mail
    password: str = Field(
        ..., min_length=8, max_length=128
    )  # Wymagane minimum 8 znaków
    phone_number: Optional[str] = Field(None, pattern=r"^\+?[0-9]{9,15}$")
    first_name: Optional[str] = Field(None, max_length=100)
    terms_accepted: bool
    privacy_policy_accepted: bool
    marketing_push: bool = False
    marketing_sms: bool = False


class UserLogin(BaseModel):
    """Dane przesyłane w formacie JSON podczas logowania."""

    email: EmailStr
    password: str


class ConsentsUpdate(BaseModel):
    """Dane do aktualizacji opcjonalnych zgód marketingowych w ustawieniach."""

    marketing_push: Optional[bool] = None
    marketing_sms: Optional[bool] = None


# --- SCHEMATY WYJŚCIOWE (Formatowanie danych wysyłanych do frontendu) ---


class LoyaltyCardOut(BaseModel):
    card_number: str
    points_balance: int
    barcode_format: str = (
        "EAN13"  # Wskazówka dla biblioteki rysującej kod kreskowy na ekranie telefonu
    )
    model_config = ConfigDict(
        from_attributes=True
    )  # Pozwala konwertować obiekt SQLAlchemy bezpośrednio na JSON


class ConsentsOut(BaseModel):
    terms_accepted: bool
    privacy_policy_accepted: bool
    marketing_push: bool
    marketing_sms: bool
    model_config = ConfigDict(from_attributes=True)


class UserOut(BaseModel):
    """Pełny profil użytkownika wysyłany do aplikacji (celowo pomijamy password_hash!)."""

    id: UUID
    email: EmailStr
    first_name: Optional[str]
    phone_number: Optional[str]
    created_at: datetime
    loyalty_card: Optional[LoyaltyCardOut]
    consents: Optional[ConsentsOut]
    model_config = ConfigDict(from_attributes=True)


class TokenData(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int  # Czas ważności w sekundach (ułatwia frontendowi planowanie odświeżenia sesji)


class AuthResponse(BaseModel):
    """Pakiet startowy zwracany po poprawnym zalogowaniu lub rejestracji."""

    token: TokenData
    user: UserOut


class DemoPointsIn(BaseModel):
    """Dane wejściowe do testowego naliczania punktów w trybie demo (BE-1 / US-04)."""

    points: int = Field(default=10, ge=1, le=10000)
    reason: Optional[str] = Field(default="Zakupy testowe (tryb demo)", max_length=150)


class HealthOut(BaseModel):
    """Status zdrowia usługi API oraz bazy danych (BE-1)."""

    status: str
    database: str
    version: str
    timestamp: datetime


class PromotionOut(BaseModel):
    """Pojedyncza promocja produktowa zwracana do katalogu (BE-3 / US-06)."""

    id: UUID
    title: str
    description: Optional[str]
    category: str
    regular_price: Decimal
    promo_price: Decimal
    discount_label: Optional[str]
    unit: str
    image_url: Optional[str]
    requires_app_card: bool
    valid_from: date
    valid_to: date
    model_config = ConfigDict(from_attributes=True)


class LeafletPageOut(BaseModel):
    """Pojedyncza strona aktualnej gazetki promocyjnej (BE-3 / US-05)."""

    id: UUID
    page_number: int
    image_url: str
    title: Optional[str]
    model_config = ConfigDict(from_attributes=True)


class LeafletOut(BaseModel):
    """Aktualna gazetka wraz z listą stron (BE-3 / US-05)."""

    id: UUID
    title: str
    valid_from: date
    valid_to: date
    cover_image_url: Optional[str]
    total_pages: int
    pages: List[LeafletPageOut]
    model_config = ConfigDict(from_attributes=True)


class StoreOut(BaseModel):
    """Dane sklepu Dino z bazy (BE-4)."""

    id: UUID
    store_code: str
    name: str
    city: str
    address: str
    postal_code: str
    opening_hours: str
    latitude: Optional[Decimal]
    longitude: Optional[Decimal]
    model_config = ConfigDict(from_attributes=True)


class ShoppingListItem(Base):
    """Model ORM odpowiadający tabeli 'shopping_list_items' (Lista Zakupów US-07 – US-09)."""

    __tablename__ = "shopping_list_items"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        index=True,
        nullable=False,
    )
    promotion_id = Column(
        UUID(as_uuid=True),
        ForeignKey("promotions.id", ondelete="SET NULL"),
        nullable=True,
    )
    name = Column(String(200), nullable=False)
    quantity = Column(Integer, nullable=False, default=1)
    unit = Column(String(30), nullable=False, default="szt.")
    estimated_price = Column(Numeric(10, 2), nullable=True)
    is_purchased = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    user = relationship("User")
    promotion = relationship("Promotion")
