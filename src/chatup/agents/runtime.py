from contextlib import AbstractContextManager
from dataclasses import dataclass, field
from langchain_core.messages import BaseMessage
from langgraph.graph.state import CompiledStateGraph, RunnableConfig
from langgraph.checkpoint.postgres import PostgresSaver
from chatup.agents.build import build_agent
from chatup.agents.utils import checkpoint_messages_to_chat, extract_assistant_reply
from chatup.config import Settings

@dataclass
class appRuntime:
    settings : Settings
    agent : CompiledStateGraph
    checkpointer : PostgresSaver
    _checkpointer_cm: AbstractContextManager[PostgresSaver] | None = field(
        default=None,
        repr=False,
    )

    def chat(self,user_id:str,thread_id:str,user_message:str)->tuple[str,list[BaseMessage]]:
        config = self._chat_config(user_id,thread_id)
        self.agent.invoke(
            {"messages":[{"role":"user","content":user_message}]},
            config = config
        )
        snapshot = self.agent.get_state(config)
        messages = (snapshot.values or {}).get("messages") or []

        return extract_assistant_reply(messages),messages

    def _chat_config(self,user_id:str,thread_id:str)->RunnableConfig:
        return{
            "configurable":{
                "thread_id":thread_id,
                "langgraph_user_id":user_id,
                "user_id":user_id
            }
        }

    def get_chat_history(self,user_id:str,thread_id:str)-> list[dict[str, str]]:
        config = self._chat_config(user_id,thread_id)
        snapshot = self.agent.get_state(config)
        messages = (snapshot.values or {}).get("messages") or []
        return checkpoint_messages_to_chat(messages)

def create_app_runtime(settings: Settings) -> appRuntime:
    checkpointer_cm = PostgresSaver.from_conn_string(settings.database_url)
    checkpointer = checkpointer_cm.__enter__()
    checkpointer.setup()
    agent = build_agent(settings, checkpointer)
    return appRuntime(
        settings=settings,
        checkpointer=checkpointer,
        agent=agent,
        _checkpointer_cm=checkpointer_cm,
    )