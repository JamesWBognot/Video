import base64
import hashlib
import hmac
import json
import secrets
import time

from argon2 import PasswordHasher
from argon2.exceptions import Argon2Error, InvalidHashError
from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

from .config import get_settings

_hasher = PasswordHasher()
# Verified against when the email is unknown, so response time does not reveal which emails exist.
_DUMMY = _hasher.hash("not-a-real-password")


def hash_password(password: str) -> str:
    return _hasher.hash(password)


def verify_password(stored: str | None, password: str) -> bool:
    try:
        return _hasher.verify(stored or _DUMMY, password) and stored is not None
    except (Argon2Error, InvalidHashError):
        return False


def new_token() -> tuple[str, str]:
    token = secrets.token_urlsafe(32)
    return token, hash_token(token)


def hash_token(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def _derive(purpose: str) -> bytes:
    return HKDF(hashes.SHA256(), 32, b"reelforge", purpose.encode()).derive(get_settings().secret_key.encode())


def encrypt(value: str) -> str:
    return Fernet(base64.urlsafe_b64encode(_derive("credentials"))).encrypt(value.encode()).decode()


def decrypt(value: str) -> str:
    try:
        return Fernet(base64.urlsafe_b64encode(_derive("credentials"))).decrypt(value.encode()).decode()
    except InvalidToken as e:
        raise RuntimeError("A stored credential cannot be decrypted. Was RF_SECRET_KEY changed?") from e


def sign_state(data: dict, ttl: int = 600) -> str:
    body = base64.urlsafe_b64encode(json.dumps({**data, "exp": int(time.time()) + ttl}).encode()).decode()
    return f"{body}.{hmac.new(_derive('state'), body.encode(), hashlib.sha256).hexdigest()}"


def read_state(value: str) -> dict | None:
    body, _, mac = value.partition(".")
    if not hmac.compare_digest(hmac.new(_derive("state"), body.encode(), hashlib.sha256).hexdigest(), mac):
        return None
    data = json.loads(base64.urlsafe_b64decode(body))
    return data if data["exp"] > time.time() else None
