from gigachat import GigaChat
from config.singleton import singleton
import os

from custom_agent.custom_giga_agent import CustomGigaChat

@singleton
class GigaChatSupport:
    def __init__(self):
        LLM_CRED = os.getenv('LLM_CRED', default="Njk5OGM4NjktZTYxYi00ZWZlLWE5NDgtZjk5NGQxZDg2MDIzOjIzMzE2NjQ5LWExMDAtNGQ3NS04YmYyLTlhODdiNzk4YWVjOQ==")
        self.giga = CustomGigaChat(credentials=LLM_CRED,verify_ssl_certs=False,model="GigaChat-Pro", temperature=0.2)
        self.giga_chat = GigaChat(credentials=LLM_CRED,verify_ssl_certs=False,model="GigaChat-Pro")