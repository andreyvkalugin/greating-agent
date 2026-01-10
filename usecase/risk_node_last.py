from agent.agent_support import AgentResponseProvider
from config.singleton import singleton

@singleton
class RiskNodeLast:
    def __init__(self):
        self.agent = AgentResponseProvider()

    def execute(self,state):
        last_message = state['messages'][-1]
        # response = self.agent.get_reply(last_message)
        return {'messages': state['messages'] + ["Yo! Yo!"]}