"""Educational password hashing and signed-token demo; NOT production auth.

Uses PBKDF2-HMAC, random salts, HMAC signatures, and constant-time comparisons.
No credential database, HTTP transport, refresh tokens, or authorization system.
"""
import base64
import hashlib
import hmac
import json
import secrets
import time

ITERATIONS = 600_000


def _b64(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _unb64(value: str) -> bytes:
    return base64.urlsafe_b64decode(value + "=" * (-len(value) % 4))


def hash_password(password: str) -> str:
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, ITERATIONS)
    return f"pbkdf2_sha256${ITERATIONS}${_b64(salt)}${_b64(digest)}"


def verify_password(password: str, stored_hash: str) -> bool:
    try:
        algorithm, rounds, salt, digest = stored_hash.split("$")
        if algorithm != "pbkdf2_sha256" or int(rounds) != ITERATIONS:
            return False
        expected = _unb64(digest)
        actual = hashlib.pbkdf2_hmac("sha256", password.encode(), _unb64(salt), ITERATIONS)
        return hmac.compare_digest(actual, expected)
    except (ValueError, TypeError):
        return False


def issue_token(subject: str, secret: bytes, ttl_seconds: int = 300, now: int | None = None) -> str:
    if len(secret) < 32 or ttl_seconds <= 0:
        raise ValueError("Use a secret of at least 32 bytes and a positive TTL")
    current = int(time.time()) if now is None else now
    payload = _b64(json.dumps({"sub": subject, "exp": current + ttl_seconds},
                              separators=(",", ":"), sort_keys=True).encode())
    signature = _b64(hmac.new(secret, payload.encode(), hashlib.sha256).digest())
    return f"{payload}.{signature}"


def validate_token(token: str, secret: bytes, now: int | None = None) -> str | None:
    try:
        payload, signature = token.split(".")
        expected = hmac.new(secret, payload.encode(), hashlib.sha256).digest()
        if not hmac.compare_digest(expected, _unb64(signature)):
            return None
        claims = json.loads(_unb64(payload))
        current = int(time.time()) if now is None else now
        if not isinstance(claims["exp"], int) or claims["exp"] <= current:
            return None
        if not isinstance(claims["sub"], str) or not claims["sub"]:
            return None
        return claims["sub"]
    except (ValueError, KeyError, TypeError, UnicodeDecodeError):
        return None


if __name__ == "__main__":
    secret = secrets.token_bytes(32)  # Demo only; restart invalidates old tokens.
    stored = hash_password("example-password-not-a-real-secret")
    print("Password verification:", verify_password("example-password-not-a-real-secret", stored))
    token = issue_token("demo-user", secret)
    print("Token validated for:", validate_token(token, secret))
    # Do not log actual tokens or passwords in real applications.
