from fastapi import APIRouter, Form
from app.services.orchestrator import handle_query
from app.core.config import settings

router = APIRouter()

@router.post("/search")
async def search(
    query: str = Form(...),
):
    result = await handle_query(
        query=query,
    )

    return {
        "success": True,
        "data": result,
    }