from chatup.config import Settings
from langgraph.checkpoint.postgres import PostgresSaver
from langgraph.graph.state import CompiledStateGraph
from langchain.agents import create_agent
from langchain_groq import ChatGroq

def build_agent(settings:Settings,checkpointer:PostgresSaver)->CompiledStateGraph:
    print("*"*100,settings.chat_model,"*"*100)

    chat_model = ChatGroq(
        model=settings.chat_model,
        api_key=settings.openai_api_key
    )
    return create_agent(
        model = chat_model,
        tools = [],
        checkpointer=checkpointer
    ).with_config({"recursion_limit":50})