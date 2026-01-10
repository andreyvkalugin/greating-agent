from config.singleton import singleton
from usecase.model import ChatState
from usecase.risk_node import RiskNode
from usecase.risk_node_last import RiskNodeLast
from langchain.chat_models import init_chat_model
from langchain_core.tools import tool

from langgraph.prebuilt import ToolNode
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langgraph.graph import StateGraph, START, END

@singleton
class GraphSupport:
    def __init__(self):
        self.create_graph(
            node=RiskNode(),
            node_last=RiskNodeLast()
        )

    def create_graph(self, node, node_last):
        builder = StateGraph(ChatState)
        builder.add_node('node', node.execute)
        builder.add_node('last_node', node_last.execute)
        builder.add_edge(START, 'node')
        builder.add_edge('node', 'last_node')
        builder.add_edge('last_node', END)

        self.graph = builder.compile()

    async def execute(self,user_message: str):
        # state = {'messages': [{'role': 'user', 'content': user_message}]},
        state = await self.graph.ainvoke({"messages": [HumanMessage(content=user_message)]})
        return state['messages'][-1]