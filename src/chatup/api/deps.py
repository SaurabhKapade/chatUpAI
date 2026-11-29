from __future__ import annotations

from fastapi import HTTPException, Header



def requre_user_id(
    user_ID:str | None = Header(None,alias="user_ID")
)->str:
    if user_ID is None:
        raise HTTPException(status_code=404,detail="user_ID header is required")
    user_id = user_ID.strip()
    if user_id is None:
        raise HTTPException(status_code=404,detail="user_ID header is required")
    return user_id
   
def shutdown_runtime() -> None:
    return None
