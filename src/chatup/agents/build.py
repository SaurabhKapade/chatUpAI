from chatup.config import Settings
from langgraph.checkpoint.postgres import PostgresSaver
from langgraph.graph.state import CompiledStateGraph
from langchain.agents import create_agent

def build_agent(settings:Settings,checkpointer:PostgresSaver)->CompiledStateGraph:
    return create_agent(
        Settings.chat_model,
        tools = [],
        checkpointer=checkpointer
    ).with_config({"recursion_limit":50})