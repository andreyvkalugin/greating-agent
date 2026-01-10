from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain.agents.factory import create_agent

from agent.llm_support import GigaChatSupport
from tools.chroma_helper import ChromaRetrieverToolHelper
from tools.tool_helper import name_selector

from config.singleton import singleton

@singleton
class AgentResponseProvider:
    def __init__(self):
        self.llm = GigaChatSupport()
        retriever_helper = ChromaRetrieverToolHelper()
        self.chroma_retriever_tool = retriever_helper.chroma_retriever

    async def get_reply(self, user_prompt):
        functions = [name_selector, self.chroma_retriever_tool]
        agent_executor = create_agent(self.llm.giga, functions)
        # {"messages": [{"role": "user", "content": "what is the weather in sf"}]}
        # resp = await agent_executor.ainvoke({"messages": [HumanMessage(content=user_prompt)]})
        resp = await agent_executor.ainvoke(user_prompt)
        return resp['messages'][-1].content