from pwdlib import PasswordHash
from datetime import datetime, timedelta, timezone
from uuid import uuid4
import jwt
from app.core.config import settings

password_hasher = PasswordHash.recommended()


def hash_password(password: str) -> str:
    """
    Generate a secure hash from a plain-text password.
    """
    return password_hasher.hash(password)


def verify_password(
    plain_password: str,
    hashed_password: str,
) -> bool:
    """
    Verify a plain-text password against a stored hash.
    """
    return password_hasher.verify(
        plain_password,
        hashed_password,
    )
DUMMY_PASSWORD_HASH= hash_password(uuid4().hex)
def create_access_token(user_id: int) -> str:
    now=datetime.now(timezone.utc)
    expires_at=now+timedelta(
        minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )
    payload = {
        "sub": str(user_id),
        "type": "access",
        "iat": now,
        "exp": expires_at,
        "iss": settings.JWT_ISSUER,
        "aud": settings.JWT_AUDIENCE,
        "jti": str(uuid4()),
    }
    token = jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM,
    )

    return token