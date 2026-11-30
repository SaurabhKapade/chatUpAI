from datetime import datetime
from fastapi import APIRouter, Query

from chatup.api.deps import PoolDep, UserDep
from chatup.schemas import ThreadCreate, ThreadUpdate
from chatup.schemas.api import ThreadResponse
from chatup.services.threads import create_thread_for_user, get_thread_for_user, rename_thread

router = APIRouter(prefix="/api/threads",tags=["threads"])


def _timestamp(value: object) -> str | None:
    if value is None:
        return None
    if isinstance(value, datetime):
        return value.isoformat()
    return str(value)


def _to_response(row: dict) -> ThreadResponse:
    return ThreadResponse(
        thread_id=row["thread_id"],
        title=row["title"],
        created_at=_timestamp(row.get("created_at")),
        updated_at=_timestamp(row.get("updated_at")),
    )

@router.get("/",response_model=list[ThreadResponse])
def list_threads(
    pool:PoolDep,
    user_id: UserDep
) -> list[ThreadResponse]:
    return [_to_response(row) for row in get_thread_for_user(pool,user_id) ]


@router.post("/", response_model=ThreadResponse)
def create_thread(
    body: ThreadCreate,
    pool: PoolDep,
    user_id: UserDep,
) -> ThreadResponse:
    row = create_thread_for_user(pool, user_id, body.title)
    return _to_response(row)


@router.patch("/{thread_id}", response_model=ThreadResponse)
@router.put("/{thread_id}", response_model=ThreadResponse)
def update_thread(
    thread_id: str,
    body: ThreadUpdate,
    pool: PoolDep,
    user_id: UserDep,
) -> ThreadResponse:
    row = rename_thread(pool, user_id, thread_id, body.title)
    return _to_response(row)