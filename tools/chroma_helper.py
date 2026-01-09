# from langchain_gigachat.tools.giga_tool import giga_tool
from pydantic import BaseModel, Field
from langchain_core.tools import create_retriever_tool

from config.singleton import singleton
from vector_store.chroma_support import ChromaSupport


@singleton
class ChromaRetrieverToolHelper:
    def __init__(self):
        chroma = ChromaSupport()
        retriever = chroma.db.as_retriever(search_kwargs={"k": 4})
        self.chroma_retriever = create_retriever_tool(retriever, name = 'greeting_search', description='search greetings')