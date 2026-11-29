from fastapi import APIRouter, Query

from chatup.schemas.api import ThreadResponse

router = APIRouter(prefix="/api/threads",tags=["threads"])

@router.get("/",response_model=ThreadResponse)
def list_threads(
    user_id:str = Query(...,description="The User Id")
) -> list[ThreadResponse]:
    return []