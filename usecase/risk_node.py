from agent.agent_support import AgentResponseProvider
from config.singleton import singleton

@singleton
class RiskNode:
    def __init__(self):
        self.agent = AgentResponseProvider()

    async def execute(self,state):
        # user_prompt = state['messages']
        response = await self.agent.get_reply(state)
        return {'messages': state['messages'] + [response]}