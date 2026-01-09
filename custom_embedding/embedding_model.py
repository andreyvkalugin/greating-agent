import numpy as np
from typing import List

from agent.llm_support import GigaChatSupport
from config.singleton import singleton
    
@singleton    
class EmbeddingsSupport:
    def __init__(self):
        self.model = GigaChatSupport()
    
    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        return [t.embedding for t in self.model.giga_chat.embeddings(texts).data]
    
    def embed_query(self, query: str) -> List[float]:
        result = [t.embedding for t in self.model.giga_chat.embeddings([query]).data]
        return np.concatenate(result).tolist()