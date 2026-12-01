from fastapi import APIRouter, HTTPException, Query
from starlette.types import AppType

from chatup.api.deps import AppRuntimeDep, PoolDep, UserDep
from chatup.repositories.threads import touch_thread
from chatup.schemas import ChatRequest
from chatup.schemas.api import ChatResponse, MessageResponse
from chatup.services.chat import chat_once, get_thread_messages

router = APIRouter(prefix="/api/threads",tags=["chat"])

@router.get("/{thread_id}/messages",response_model=MessageResponse)
def list_thread_messages(
    pool:PoolDep,
    runtime:AppRuntimeDep,
    thread_id:str,
    user_id: UserDep
)-> MessageResponse:
    messages =  get_thread_messages(pool,runtime,user_id,thread_id)
    return MessageResponse(thread_id=thread_id, messages=messages)


@router.post("/{thread_id}/chat",response_model=ChatResponse)
def chat_in_thread(
    thread_id:str,
    body:ChatRequest,
    pool:PoolDep,
    app_runtime:AppRuntimeDep,
    user_id:UserDep
)->ChatResponse:
    try:
        reply,thread_id = chat_once(pool,app_runtime,user_id,thread_id,body.message)
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500,detail=str(e))
    touch_thread(pool,thread_id)
    return ChatResponse(thread_id=thread_id,reply=reply)

