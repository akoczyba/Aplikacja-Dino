from fastapi import FastAPI, Depends, HTTPException, Request, status
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
import jwt
from uuid import UUID
from datetime import datetime, timezone, date
from typing import Optional, List
from fastapi import Query
from sqlalchemy import text

from decimal import Decimal
from sqlalchemy import or_

from . import models, schemas, security
from .database import engine, get_db

# Automatyczne utworzenie tabel w bazie, jeśli jeszcze nie istnieją
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Dino Mobile API",
    description="Backend obsługujący autoryzację użytkowników i karty lojalnościowe aplikacji Dino.",
    version="1.0.0",
)

# Konfiguracja CORS - pozwala aplikacji mobilnej/webowej łączyć się z API z innych domen/portów
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # W produkcji warto ograniczyć do konkretnych domen aplikacji
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Schemat autoryzacji oczekujący nagłówka HTTP: "Authorization: Bearer <twój_token>"
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


# --- GLOBALNA OBSŁUGA BŁĘDÓW (Spójny format JSON dla frontendu) ---


@app.exception_handler(HTTPException)
async def custom_http_exception_handler(request: Request, exc: HTTPException):
    """Przechwytuje standardowe błędy HTTP (400, 401, 404, 409) i formatuje je pod frontend."""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "error_code": f"HTTP_{exc.status_code}",
            "message": exc.detail,
            "data": None,
        },
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """Przechwytuje błędy walidacji Pydantic (422) i mapuje je na konkretne pola formularza."""
    field_errors = {}
    for err in exc.errors():
        field_name = str(
            err["loc"][-1]
        )  # Nazwa błędnego pola (np. 'email' lub 'password')
        field_errors[field_name] = err["msg"]

    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "success": False,
            "error_code": "VALIDATION_ERROR",
            "message": "Sprawdź poprawność wprowadzonych danych.",
            "field_errors": field_errors,
            "data": None,
        },
    )


# --- MECHANIZM AUTORYZACJI ŻĄDAŃ ---


def get_current_user(
    token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)
) -> models.User:
    """
    Funkcja pomocnicza (Dependency) wstrzykiwana do chronionych endpointów.
    Weryfikuje podpis tokena JWT i zwraca obiekt zalogowanego użytkownika z bazy.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Sesja wygasła lub token jest nieprawidłowy.",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        # Dekodowanie tokena z jawnym wymuszeniem algorytmu HS256
        payload = jwt.decode(
            token, security.SECRET_KEY, algorithms=[security.ALGORITHM]
        )
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except jwt.PyJWTError:
        raise credentials_exception

    # Pobranie użytkownika z bazy na podstawie ID zaszytego w tokenie
    user = db.query(models.User).filter(models.User.id == UUID(user_id)).first()
    if user is None or not user.is_active:
        raise credentials_exception
    return user


# --- ENDPOINTY API ---


@app.post(
    "/auth/register",
    response_model=schemas.ApiResponse[schemas.AuthResponse],
    status_code=status.HTTP_201_CREATED,
)
def register_user(user_in: schemas.UserCreate, db: Session = Depends(get_db)):
    """Rejestruje nowego użytkownika, zapisuje zgody RODO, tworzy kartę Dino i od razu loguje."""
    # 1. Sprawdzenie obowiązkowych zgód prawnych
    if not (user_in.terms_accepted and user_in.privacy_policy_accepted):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Akceptacja regulaminu i polityki prywatności jest wymagana.",
        )

    # 2. Sprawdzenie unikalności adresu e-mail
    if db.query(models.User).filter(models.User.email == user_in.email).first():
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Konto z tym adresem e-mail już istnieje.",
        )

    # 3. Sprawdzenie unikalności numeru telefonu (jeśli został podany)
    if (
        user_in.phone_number
        and db.query(models.User)
        .filter(models.User.phone_number == user_in.phone_number)
        .first()
    ):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Ten numer telefonu jest już przypisany do innego konta.",
        )

    # 4. Utworzenie rekordu użytkownika z zahashowanym hasłem
    new_user = models.User(
        email=user_in.email,
        phone_number=user_in.phone_number,
        first_name=user_in.first_name,
        password_hash=security.hash_password(user_in.password),
    )
    db.add(new_user)
    db.flush()  # Wysyła INSERT do bazy bez zamykania transakcji, aby uzyskać wygenerowane new_user.id

    # 5. Zapisanie zgód RODO powiązanych z nowym użytkownikiem
    consents = models.UserConsent(
        user_id=new_user.id,
        terms_accepted=user_in.terms_accepted,
        privacy_policy_accepted=user_in.privacy_policy_accepted,
        marketing_push=user_in.marketing_push,
        marketing_sms=user_in.marketing_sms,
    )
    db.add(consents)

    # 6. Wygenerowanie unikalnej wirtualnej karty Dino dla użytkownika
    loyalty_card = models.LoyaltyCard(
        user_id=new_user.id, card_number=security.generate_dino_card_number()
    )
    db.add(loyalty_card)

    # Zatwierdzenie całej transakcji (wszystkie 3 tabele zapisują się atomowo)
    db.commit()
    db.refresh(new_user)

    # 7. Wygenerowanie tokena JWT, aby frontend od razu przekierował użytkownika do ekranu głównego
    access_token = security.create_access_token(user_id=str(new_user.id))
    token_data = schemas.TokenData(
        access_token=access_token, expires_in=security.ACCESS_TOKEN_EXPIRE_MINUTES * 60
    )

    return schemas.ApiResponse(
        message="Konto zostało utworzone pomyślnie.",
        data=schemas.AuthResponse(token=token_data, user=new_user),
    )


@app.post("/auth/login", response_model=schemas.ApiResponse[schemas.AuthResponse])
def login(credentials: schemas.UserLogin, db: Session = Depends(get_db)):
    """Weryfikuje e-mail oraz hasło i zwraca token dostępowy wraz z danymi karty."""
    user = db.query(models.User).filter(models.User.email == credentials.email).first()

    # Celowo zwracamy ten sam komunikat błędu dla złego e-maila i złego hasła (ochrona przed enumeracją kont)
    if not user or not security.verify_password(
        credentials.password, user.password_hash
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Nieprawidłowy adres e-mail lub hasło.",
        )

    access_token = security.create_access_token(user_id=str(user.id))
    token_data = schemas.TokenData(
        access_token=access_token, expires_in=security.ACCESS_TOKEN_EXPIRE_MINUTES * 60
    )

    return schemas.ApiResponse(
        message="Zalogowano pomyślnie.",
        data=schemas.AuthResponse(token=token_data, user=user),
    )


@app.get("/users/me", response_model=schemas.ApiResponse[schemas.UserOut])
def read_users_me(current_user: models.User = Depends(get_current_user)):
    """
    Zwraca aktualne dane zalogowanego użytkownika (w tym numer karty i saldo punktów).
    Wywoływane przez aplikację mobilną podczas uruchamiania.
    """
    return schemas.ApiResponse(message="Pobrano dane profilu.", data=current_user)


@app.patch(
    "/users/me/consents", response_model=schemas.ApiResponse[schemas.ConsentsOut]
)
def update_consents(
    consents_in: schemas.ConsentsUpdate,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Aktualizuje ustawienia powiadomień push i SMS w profilu użytkownika."""
    if consents_in.marketing_push is not None:
        current_user.consents.marketing_push = consents_in.marketing_push
    if consents_in.marketing_sms is not None:
        current_user.consents.marketing_sms = consents_in.marketing_sms

    db.commit()
    db.refresh(current_user.consents)

    return schemas.ApiResponse(
        message="Zaktualizowano zgody marketingowe.", data=current_user.consents
    )


@app.get("/health", response_model=schemas.ApiResponse[schemas.HealthOut])
def health_check(db: Session = Depends(get_db)):
    """Endpoint GET /health dla automatycznych testów CI/QA (BE-1)."""
    try:
        db.execute(text("SELECT 1"))
        db_status = "connected"
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Brak połączenia z bazą danych PostgreSQL.",
        )

    return schemas.ApiResponse(
        message="Usługa API działa poprawnie.",
        data=schemas.HealthOut(
            status="ok",
            database=db_status,
            version=app.version,
            timestamp=datetime.now(timezone.utc),
        ),
    )


@app.post(
    "/loyalty-card/demo-points",
    response_model=schemas.ApiResponse[schemas.LoyaltyCardOut],
)
def add_demo_points(
    payload: schemas.DemoPointsIn = schemas.DemoPointsIn(),
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Testowe naliczanie punktów do karty użytkownika w trybie demo (BE-1 / US-04)."""
    if current_user.loyalty_card is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Użytkownik nie posiada przypisanej karty lojalnościowej.",
        )

    current_user.loyalty_card.points_balance += payload.points
    db.commit()
    db.refresh(current_user.loyalty_card)

    return schemas.ApiResponse(
        message=f"Doliczono {payload.points} pkt w trybie demo.",
        data=current_user.loyalty_card,
    )


@app.get(
    "/promotions",
    response_model=schemas.ApiResponse[List[schemas.PromotionOut]],
)
def get_promotions(
    category: Optional[str] = Query(default=None),
    search: Optional[str] = Query(default=None),
    only_valid: bool = Query(default=True),
    db: Session = Depends(get_db),
):
    """Katalog przecenionych produktów z opcjonalnym filtrowaniem po kategorii (BE-3 / US-06)."""
    query = db.query(models.Promotion).filter(models.Promotion.is_active.is_(True))

    if only_valid:
        today = date.today()
        query = query.filter(
            models.Promotion.valid_from <= today,
            models.Promotion.valid_to >= today,
        )

    if category:
        query = query.filter(models.Promotion.category.ilike(category.strip()))

    if search:
        pattern = f"%{search.strip()}%"
        query = query.filter(
            models.Promotion.title.ilike(pattern)
            | models.Promotion.description.ilike(pattern)
        )

    promotions = query.order_by(models.Promotion.category, models.Promotion.title).all()
    return schemas.ApiResponse(message="Pobrano listę promocji.", data=promotions)


@app.get(
    "/promotions/categories",
    response_model=schemas.ApiResponse[List[str]],
)
def get_promotion_categories(db: Session = Depends(get_db)):
    """Lista dostępnych kategorii promocji (BE-3 / US-06)."""
    rows = (
        db.query(models.Promotion.category)
        .filter(models.Promotion.is_active.is_(True))
        .distinct()
        .order_by(models.Promotion.category)
        .all()
    )
    return schemas.ApiResponse(
        message="Pobrano kategorie promocji.",
        data=[row[0] for row in rows],
    )


@app.get(
    "/leaflet/current",
    response_model=schemas.ApiResponse[schemas.LeafletOut],
)
def get_current_leaflet(db: Session = Depends(get_db)):
    """Strony aktualnej gazetki promocyjnej (BE-3 / US-05)."""
    leaflet = (
        db.query(models.Leaflet)
        .filter(models.Leaflet.is_current.is_(True))
        .order_by(models.Leaflet.valid_from.desc())
        .first()
    )

    if leaflet is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Brak aktywnej gazetki promocyjnej.",
        )

    return schemas.ApiResponse(
        message="Pobrano aktualną gazetkę promocyjną.",
        data=schemas.LeafletOut(
            id=leaflet.id,
            title=leaflet.title,
            valid_from=leaflet.valid_from,
            valid_to=leaflet.valid_to,
            cover_image_url=leaflet.cover_image_url,
            total_pages=len(leaflet.pages),
            pages=leaflet.pages,
        ),
    )


@app.get(
    "/stores",
    response_model=schemas.ApiResponse[List[schemas.StoreOut]],
)
def get_stores(
    city: Optional[str] = Query(default=None),
    db: Session = Depends(get_db),
):
    """Lista marketów Dino z bazy (BE-4)."""
    query = db.query(models.Store).filter(models.Store.is_active.is_(True))
    if city:
        query = query.filter(models.Store.city.ilike(f"%{city.strip()}%"))

    stores = query.order_by(models.Store.city, models.Store.name).all()
    return schemas.ApiResponse(message="Pobrano listę sklepów Dino.", data=stores)


@app.post(
    "/users/me/loyalty/demo-points",
    response_model=schemas.ApiResponse[schemas.UserOut],
)
def add_demo_points_frontend_contract(
    payload: schemas.DemoPointsIn = schemas.DemoPointsIn(),
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Endpoint dopasowany do wywołania z aplikacji frontendowej Jakuba:
    POST /users/me/loyalty/demo-points -> zwraca UserOut z zagnieżdżonym loyalty_card.points_balance.
    """
    if current_user.loyalty_card is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Użytkownik nie posiada przypisanej karty lojalnościowej.",
        )

    current_user.loyalty_card.points_balance += payload.points
    db.commit()
    db.refresh(current_user)

    return schemas.ApiResponse(
        message=f"Naliczono +{payload.points} pkt w trybie demo.",
        data=current_user,
    )


@app.get(
    "/stores/search",
    response_model=schemas.ApiResponse[List[schemas.StoreOut]],
)
def search_stores(
    q: Optional[str] = Query(
        default=None,
        description="Uniwersalna fraza wyszukiwania (miasto, kod pocztowy lub ulica).",
    ),
    city: Optional[str] = Query(default=None, description="Nazwa miasta."),
    postal_code: Optional[str] = Query(
        default=None, description="Kod pocztowy (np. '42-224' lub '42-')."
    ),
    db: Session = Depends(get_db),
):
    """Wyszukiwarka sklepów Dino po nazwie miasta, kodzie pocztowym lub frazie (BE-6 / US-10)."""
    query = db.query(models.Store).filter(models.Store.is_active.is_(True))

    if q and q.strip():
        pattern = f"%{q.strip()}%"
        query = query.filter(
            or_(
                models.Store.city.ilike(pattern),
                models.Store.postal_code.ilike(pattern),
                models.Store.address.ilike(pattern),
                models.Store.name.ilike(pattern),
            )
        )

    if city and city.strip():
        query = query.filter(models.Store.city.ilike(f"%{city.strip()}%"))

    if postal_code and postal_code.strip():
        normalized_postal = postal_code.strip()
        query = query.filter(models.Store.postal_code.ilike(f"%{normalized_postal}%"))

    stores = query.order_by(models.Store.city, models.Store.name).all()
    return schemas.ApiResponse(
        message="Pobrano wyniki wyszukiwania sklepów Dino.",
        data=stores,
    )


def _build_shopping_list_summary(
    items: List[models.ShoppingListItem],
) -> schemas.ShoppingListSummaryOut:
    total_items = len(items)
    purchased_items = sum(1 for item in items if item.is_purchased)
    estimated_total = sum(
        (
            (item.estimated_price or Decimal("0.00")) * item.quantity
            for item in items
            if not item.is_purchased
        ),
        Decimal("0.00"),
    )
    return schemas.ShoppingListSummaryOut(
        total_items=total_items,
        purchased_items=purchased_items,
        remaining_items=total_items - purchased_items,
        estimated_total=estimated_total,
        items=items,
    )


@app.get(
    "/shopping-list",
    response_model=schemas.ApiResponse[schemas.ShoppingListSummaryOut],
)
def get_shopping_list(
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Pobiera listę zakupów zalogowanego użytkownika (BE-5 / US-07)."""
    items = (
        db.query(models.ShoppingListItem)
        .filter(models.ShoppingListItem.user_id == current_user.id)
        .order_by(
            models.ShoppingListItem.is_purchased.asc(),
            models.ShoppingListItem.created_at.desc(),
        )
        .all()
    )
    return schemas.ApiResponse(
        message="Pobrano listę zakupów.",
        data=_build_shopping_list_summary(items),
    )


@app.post(
    "/shopping-list",
    response_model=schemas.ApiResponse[schemas.ShoppingListItemOut],
    status_code=status.HTTP_201_CREATED,
)
def add_shopping_list_item(
    item_in: schemas.ShoppingListItemCreate,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Dodaje produkt do listy zakupów ręcznie lub z katalogu promocji (BE-5 / US-07)."""
    item_name = item_in.name.strip() if item_in.name else None
    item_unit = item_in.unit
    estimated_price = item_in.estimated_price

    if item_in.promotion_id:
        promo = (
            db.query(models.Promotion)
            .filter(models.Promotion.id == item_in.promotion_id)
            .first()
        )
        if promo is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Wybrana promocja nie istnieje.",
            )
        if not item_name:
            item_name = promo.title
        if item_in.unit == "szt." and promo.unit:
            item_unit = promo.unit
        if estimated_price is None:
            estimated_price = promo.promo_price

    new_item = models.ShoppingListItem(
        user_id=current_user.id,
        promotion_id=item_in.promotion_id,
        name=item_name,
        quantity=item_in.quantity,
        unit=item_unit,
        estimated_price=estimated_price,
        is_purchased=False,
    )
    db.add(new_item)
    db.commit()
    db.refresh(new_item)

    return schemas.ApiResponse(
        message="Dodano produkt do listy zakupów.",
        data=new_item,
    )


@app.patch(
    "/shopping-list/{item_id}",
    response_model=schemas.ApiResponse[schemas.ShoppingListItemOut],
)
def update_shopping_list_item(
    item_id: UUID,
    item_in: schemas.ShoppingListItemUpdate,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Aktualizuje status 'kupione', ilość lub nazwę produktu na liście (BE-5 / US-08)."""
    item = (
        db.query(models.ShoppingListItem)
        .filter(
            models.ShoppingListItem.id == item_id,
            models.ShoppingListItem.user_id == current_user.id,
        )
        .first()
    )
    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pozycja na liście zakupów nie została znaleziona.",
        )

    if item_in.name is not None:
        item.name = item_in.name.strip()
    if item_in.quantity is not None:
        item.quantity = item_in.quantity
    if item_in.unit is not None:
        item.unit = item_in.unit
    if item_in.is_purchased is not None:
        item.is_purchased = item_in.is_purchased

    db.commit()
    db.refresh(item)

    return schemas.ApiResponse(
        message="Zaktualizowano pozycję na liście zakupów.",
        data=item,
    )


@app.delete(
    "/shopping-list/purchased",
    response_model=schemas.ApiResponse[dict],
)
def clear_purchased_items(
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Usuwa wszystkie oznaczone jako 'kupione' produkty z listy użytkownika (BE-5 / US-09)."""
    deleted_count = (
        db.query(models.ShoppingListItem)
        .filter(
            models.ShoppingListItem.user_id == current_user.id,
            models.ShoppingListItem.is_purchased.is_(True),
        )
        .delete(synchronize_session=False)
    )
    db.commit()

    return schemas.ApiResponse(
        message=f"Usunięto kupione produkty ({deleted_count}).",
        data={"deleted_count": deleted_count},
    )


@app.delete(
    "/shopping-list/{item_id}",
    response_model=schemas.ApiResponse[dict],
)
def delete_shopping_list_item(
    item_id: UUID,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Usuwa pojedynczy produkt z listy zakupów użytkownika (BE-5 / US-09)."""
    item = (
        db.query(models.ShoppingListItem)
        .filter(
            models.ShoppingListItem.id == item_id,
            models.ShoppingListItem.user_id == current_user.id,
        )
        .first()
    )
    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pozycja na liście zakupów nie została znaleziona.",
        )

    db.delete(item)
    db.commit()

    return schemas.ApiResponse(
        message="Usunięto produkt z listy zakupów.",
        data={"deleted_id": str(item_id)},
    )
