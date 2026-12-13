import uuid
from sqlalchemy import (
    Column,
    String,
    Boolean,
    Integer,
    ForeignKey,
    DateTime,
    Date,
    Text,
    UniqueConstraint,
    Numeric,
)
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .database import Base


class User(Base):
    """Model ORM odpowiadający tabeli 'users' w PostgreSQL."""

    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, index=True, nullable=False)
    phone_number = Column(String(15), unique=True, nullable=True)
    password_hash = Column(String(255), nullable=False)
    first_name = Column(String(100), nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relacje po stronie Pythona ułatwiające pobieranie powiązanych danych (np. user.loyalty_card)
    # uselist=False oznacza relację 1-do-1 (jeden użytkownik ma jedną kartę i jeden zestaw zgód)
    consents = relationship(
        "UserConsent",
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan",
    )
    loyalty_card = relationship(
        "LoyaltyCard",
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan",
    )
    receipts = relationship(
        "Receipt", back_populates="user", cascade="all, delete-orphan"
    )


class UserConsent(Base):
    """Model ORM odpowiadający tabeli 'user_consents' (zgody RODO)."""

    __tablename__ = "user_consents"

    user_id = Column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), primary_key=True
    )
    terms_accepted = Column(Boolean, nullable=False, default=False)
    privacy_policy_accepted = Column(Boolean, nullable=False, default=False)
    marketing_push = Column(Boolean, nullable=False, default=False)
    marketing_sms = Column(Boolean, nullable=False, default=False)

    user = relationship("User", back_populates="consents")


class LoyaltyCard(Base):
    """Model ORM odpowiadający tabeli 'loyalty_cards' (karta klienta Dino)."""

    __tablename__ = "loyalty_cards"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        unique=True,
        nullable=False,
    )
    card_number = Column(String(20), unique=True, index=True, nullable=False)
    points_balance = Column(Integer, default=0)

    user = relationship("User", back_populates="loyalty_card")


class Receipt(Base):
    """Model ORM odpowiadający tabeli 'receipts' (e-paragony)."""

    __tablename__ = "receipts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False
    )
    store_code = Column(String(20), nullable=False)
    total_amount = Column(Numeric(10, 2), nullable=False)
    receipt_date = Column(DateTime(timezone=True), nullable=False)
    items_json = Column(JSONB, nullable=False)

    user = relationship("User", back_populates="receipts")


class Store(Base):
    """Model ORM odpowiadający tabeli 'stores' (placówki Dino)."""

    __tablename__ = "stores"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    store_code = Column(String(20), unique=True, index=True, nullable=False)
    name = Column(String(150), nullable=False)
    city = Column(String(100), index=True, nullable=False)
    address = Column(String(255), nullable=False)
    postal_code = Column(String(10), nullable=False)
    opening_hours = Column(String(100), nullable=False, default="06:00 - 22:30")
    latitude = Column(Numeric(9, 6), nullable=True)
    longitude = Column(Numeric(9, 6), nullable=True)
    is_active = Column(Boolean, default=True)


class Promotion(Base):
    """Model ORM odpowiadający tabeli 'promotions' (katalog promocji US-06)."""

    __tablename__ = "promotions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    category = Column(String(100), index=True, nullable=False)
    regular_price = Column(Numeric(10, 2), nullable=False)
    promo_price = Column(Numeric(10, 2), nullable=False)
    discount_label = Column(String(50), nullable=True)
    unit = Column(String(50), default="szt.")
    image_url = Column(String(500), nullable=True)
    requires_app_card = Column(Boolean, default=False)
    valid_from = Column(Date, nullable=False)
    valid_to = Column(Date, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class Leaflet(Base):
    """Model ORM odpowiadający tabeli 'leaflets' (gazetka promocyjna US-05)."""

    __tablename__ = "leaflets"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String(200), nullable=False)
    valid_from = Column(Date, nullable=False)
    valid_to = Column(Date, nullable=False)
    cover_image_url = Column(String(500), nullable=True)
    is_current = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    pages = relationship(
        "LeafletPage",
        back_populates="leaflet",
        order_by="LeafletPage.page_number",
        cascade="all, delete-orphan",
    )


class LeafletPage(Base):
    """Model ORM odpowiadający tabeli 'leaflet_pages' (pojedyncza strona gazetki)."""

    __tablename__ = "leaflet_pages"
    __table_args__ = (
        UniqueConstraint("leaflet_id", "page_number", name="uq_leaflet_page_number"),
    )

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    leaflet_id = Column(
        UUID(as_uuid=True),
        ForeignKey("leaflets.id", ondelete="CASCADE"),
        nullable=False,
    )
    page_number = Column(Integer, nullable=False)
    image_url = Column(String(500), nullable=False)
    title = Column(String(200), nullable=True)

    leaflet = relationship("Leaflet", back_populates="pages")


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
