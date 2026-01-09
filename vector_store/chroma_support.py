from chromadb.config import Settings

from langchain_chroma import Chroma

from config.singleton import singleton
from custom_embedding.embedding_model import EmbeddingsSupport
from loader.document_loader import LoaderSupport

@singleton
class ChromaSupport:
    def __init__(self):
        loader = LoaderSupport()
        embeddings = EmbeddingsSupport()
        self.db = Chroma.from_documents(loader.documents, embeddings, client_settings=Settings(anonymized_telemetry=False),)

    @property
    def chroma(self):
        return self.db
