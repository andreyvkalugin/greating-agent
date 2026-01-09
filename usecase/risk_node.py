from agent.agent_support import AgentResponseProvider
from config.singleton import singleton

@singleton
class RiskNode:
    def __init__(self):
        self.agent = AgentResponseProvider()

    def execute(self,state):
        user_prompt = state['messages']
        response = self.agent.get_reply(user_prompt)
        return {'messages': state['messages'] + [response]}