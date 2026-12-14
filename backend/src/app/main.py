from fastapi import FastAPI

from app.api.health import router as health_router
from app.api.webhooks import router as webhooks_router

app = FastAPI()
app.include_router(health_router)
app.include_router(webhooks_router)
