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


class ShoppingListItemCreate(BaseModel):
    """Dane nowej pozycji na liście zakupów: wpis ręczny lub z katalogu promocji (BE-5 / US-07)."""

    name: Optional[str] = Field(default=None, max_length=200)
    quantity: int = Field(default=1, ge=1, le=999)
    unit: str = Field(default="szt.", min_length=1, max_length=30)
    estimated_price: Optional[Decimal] = Field(default=None, ge=0, max_digits=10, decimal_places=2)
    promotion_id: Optional[UUID] = None

    @model_validator(mode="after")
    def name_or_promotion_required(self):
        """Pozycja musi mieć nazwę albo wskazywać promocję, z której nazwa zostanie pobrana."""
        if not (self.name and self.name.strip()) and self.promotion_id is None:
            raise ValueError("Podaj nazwę produktu lub wybierz promocję.")
        return self


class ShoppingListItemUpdate(BaseModel):
    """Częściowa aktualizacja pozycji na liście zakupów (BE-5 / US-08)."""

    name: Optional[str] = Field(default=None, min_length=1, max_length=200)
    quantity: Optional[int] = Field(default=None, ge=1, le=999)
    unit: Optional[str] = Field(default=None, min_length=1, max_length=30)
    is_purchased: Optional[bool] = None


class ShoppingListItemOut(BaseModel):
    """Pojedyncza pozycja listy zakupów zwracana do aplikacji (BE-5)."""

    id: UUID
    promotion_id: Optional[UUID]
    name: str
    quantity: int
    unit: str
    estimated_price: Optional[Decimal]
    is_purchased: bool
    created_at: Optional[datetime]
    model_config = ConfigDict(from_attributes=True)


class ShoppingListSummaryOut(BaseModel):
    """Lista zakupów użytkownika wraz z podsumowaniem (BE-5 / US-07)."""

    total_items: int
    purchased_items: int
    remaining_items: int
    estimated_total: Decimal
    items: List[ShoppingListItemOut]
