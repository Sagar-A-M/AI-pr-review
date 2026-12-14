import hashlib
import hmac

import httpx
from pydantic import SecretStr

from app.core.config import settings
from app.main import app

SECRET = "test-secret"
BODY = b'{"action": "opened"}'


def sign(body: bytes) -> str:
    digest = hmac.new(SECRET.encode(), body, hashlib.sha256).hexdigest()
    return f"sha256={digest}"


async def post_webhook(body: bytes, headers: dict[str, str]) -> httpx.Response:
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        return await client.post("/webhooks/github", content=body, headers=headers)


async def test_valid_signature_returns_202(monkeypatch):
    monkeypatch.setattr(settings, "github_webhook_secret", SecretStr(SECRET))
    response = await post_webhook(BODY, {"X-Hub-Signature-256": sign(BODY)})
    assert response.status_code == 202


async def test_bad_signature_returns_401(monkeypatch):
    monkeypatch.setattr(settings, "github_webhook_secret", SecretStr(SECRET))
    response = await post_webhook(BODY, {"X-Hub-Signature-256": "sha256=wrong"})
    assert response.status_code == 401


async def test_missing_signature_returns_401(monkeypatch):
    monkeypatch.setattr(settings, "github_webhook_secret", SecretStr(SECRET))
    response = await post_webhook(BODY, {})
    assert response.status_code == 401
