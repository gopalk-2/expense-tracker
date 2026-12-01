from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.exceptions import EmailAlreadyExistsError
from app.core.security import hash_password
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate, UserResponse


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