from fastapi import APIRouter, Query
from starlette.types import AppType

from chatup.api.deps import UserDep
from chatup.schemas.api import MessageResponse

router = APIRouter(prefix="/api/threads",tags=["chat"])

@router.get("/{thread_id}/messages",response_model=MessageResponse)
def list_thread_messages(
    thread_id:str,
    user_id:str = UserDep
)-> MessageResponse:
    return MessageResponse(thread_id=thread_id,messages=["this is sample message"])