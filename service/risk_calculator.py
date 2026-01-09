from agent.agent_support import AgentResponseProvider
from fastapi import Request
from agent.llm_support import GigaChatSupport
from usecase.graph import GraphSupport
from asgiref.sync import async_to_sync

class ResponseProvider:
    def __init__(self):
        self.chat_model = GigaChatSupport()
        # self.graph = GraphSupport()
        self.agent = AgentResponseProvider()
    
    async def execute(self, request: Request):
        body = await request.json()
        user_message = body["text"]
        return await self.agent.get_reply(user_message)

class AnswerGenerator:
    async def __call__(self, request: Request):
        provider = ResponseProvider()
        return await provider.execute(request)