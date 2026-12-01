from psycopg_pool import ConnectionPool
from chatup.api.deps import AppRuntimeDep
from chatup.config import get_settings
from chatup.services.threads import assert_thread_belong_to_user

def chat_once(pool:ConnectionPool,
              app_runtime:AppRuntimeDep,
              user_id:str,
              thread_id:str,
              user_message:str)->tuple[str,str]:
    assert_thread_belong_to_user(pool,user_id,thread_id)
    reply,messages = app_runtime.chat(user_id,thread_id,user_message)
    return reply,thread_id
