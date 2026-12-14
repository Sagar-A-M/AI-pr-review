import hashlib
import hmac

from app.core.security import verify_signature

SECRET = "test-secret"
BODY = b'{"action": "opened"}'


def sign(body: bytes, secret: str = SECRET) -> str:
    digest = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    return f"sha256={digest}"


def test_valid_signature_passes():
    assert verify_signature(SECRET, BODY, sign(BODY)) is True


def test_wrong_secret_fails():
    assert verify_signature(SECRET, BODY, sign(BODY, "other-secret")) is False


def test_tampered_body_fails():
    assert verify_signature(SECRET, b'{"action": "closed"}', sign(BODY)) is False


def test_missing_header_fails():
    assert verify_signature(SECRET, BODY, None) is False


def test_header_without_prefix_fails():
    digest = hmac.new(SECRET.encode(), BODY, hashlib.sha256).hexdigest()
    assert verify_signature(SECRET, BODY, digest) is False
