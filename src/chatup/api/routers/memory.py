from fastapi import APIRouter, Query

from chatup.schemas.api import MemoryListResponse 


router = APIRouter(prefix="/api/memory",tags=["memory"])

@router.get("/", response_model=MemoryListResponse)
def list_memory(
    user_id: str = Query(..., description="The user ID"),
) -> MemoryListResponse:
    return MemoryListResponse(
        semantic=[],
        episodes=[],
        profile=[],
        procedural=[],
    )