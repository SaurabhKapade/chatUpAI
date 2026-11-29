from fastapi import APIRouter, Query

from chatup.api.deps import UserDep
from chatup.schemas.api import ThreadResponse

router = APIRouter(prefix="/api/threads",tags=["threads"])

@router.get("/",response_model=ThreadResponse)
def list_threads(
    user_id:str = UserDep
) -> list[ThreadResponse]:
    return []