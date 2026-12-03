from fastapi import APIRouter, Depends, status,Response
from sqlalchemy.orm import Session
from typing import Annotated
from app.db.session import get_db
from app.schemas.user import UserCreate, UserResponse
from app.services.auth_service import AuthService
from fastapi.security import OAuth2PasswordRequestForm
from app.schemas.auth import TokenResponse

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)

# register endpoint using UserCreate
@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user",
)
def register(
    user_data: UserCreate,
    db: Session = Depends(get_db),
) -> UserResponse:

    service = AuthService(db)

    return service.register(user_data)

# login endpoint using OAuth2PasswordRequestForm 
@router.post(
    "/login",
    response_model=TokenResponse,
    status_code=status.HTTP_200_OK,
    summary="Authenticate a user",
)
def login(
    response: Response,
    form_data: Annotated[
        OAuth2PasswordRequestForm,
        Depends(),
    ],
    db: Session = Depends(get_db),
) -> TokenResponse:

    service = AuthService(db)

    token = service.login(
        email=form_data.username,
        password=form_data.password,
    )

    response.headers["Cache-Control"] = "no-store"
    response.headers["Pragma"] = "no-cache"

    return token