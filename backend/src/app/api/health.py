from fastapi import APIRouter

router = APIRouter()


@router.get("/healthz", include_in_schema=True, name="health")
async def health():
    return {"status": "ok"}
