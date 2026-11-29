from __future__ import annotations
from typing import Annotated

from fastapi import Depends, HTTPException, Header



def require_user_id(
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


UserDep = Annotated[str,Depends(require_user_id)]