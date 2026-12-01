from __future__ import annotations
from functools import lru_cache
from typing import Annotated

from fastapi import Depends, HTTPException, Header
from psycopg_pool import ConnectionPool

from chatup.agents.runtime import appRuntime, create_app_runtime
from chatup.config import settings
from chatup.config.pool import create_pool
from chatup.config.settings import get_settings


@lru_cache
def get_pool():
    return create_pool(settings.get_settings())

@lru_cache
def get_app_runtime(pool:ConnectionPool)->appRuntime:
    return create_app_runtime(settings.get_settings())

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
PoolDep = Annotated[ConnectionPool,Depends(get_pool)]
AppRuntimeDep = Annotated[appRuntime,Depends(get_app_runtime)]