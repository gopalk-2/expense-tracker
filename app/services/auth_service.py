from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.exceptions import EmailAlreadyExistsError , InvalidCredentialsError
from app.core.security import hash_password,DUMMY_PASSWORD_HASH,verify_password,create_access_token
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate, UserResponse
from app.core.config import settings
from app.schemas.auth import TokenResponse



class AuthService:

    def __init__(self, db: Session):
        self.db = db
        self.user_repository = UserRepository(db)

    def register(self, user_data: UserCreate) -> UserResponse:

        email = str(user_data.email)

        try:
            existing_user = self.user_repository.get_by_email(
                email
            )

            if existing_user is not None:
                raise EmailAlreadyExistsError()

            hashed_password = hash_password(
                user_data.password.get_secret_value()
            )

            user = self.user_repository.create(
                email=email,
                password_hash=hashed_password,
                full_name=user_data.full_name,
            )

            response = UserResponse.model_validate(user)

            self.db.commit()

            return response

        except IntegrityError as exc:

            self.db.rollback()

            sqlstate = getattr(exc.orig, "sqlstate", None)

            constraint_name = getattr(
                getattr(exc.orig, "diag", None),
                "constraint_name",
                None,
            )

            if (
                sqlstate == "23505"
                and constraint_name == "uq_users_email"
            ):
                raise EmailAlreadyExistsError() from exc

            raise

        except Exception:
            self.db.rollback()
            raise
    def login(self,email: str,password: str,) -> TokenResponse:

        normalized_email = email.strip().lower()

        user = self.user_repository.get_by_email(
            normalized_email
        )

        password_hash = (
            user.password_hash
            if user is not None
            else DUMMY_PASSWORD_HASH
        )

        password_valid = verify_password(
            password,
            password_hash,
        )

        if (
            user is None
            or not password_valid
            or not user.is_active
        ):
            raise InvalidCredentialsError()

        access_token = create_access_token(
            user_id=user.id
        )

        return TokenResponse(
            access_token=access_token,
            expires_in=(
                settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
            ),
        )