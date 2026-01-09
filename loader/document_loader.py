from langchain_community.document_loaders import TextLoader
from langchain_text_splitters.character import RecursiveCharacterTextSplitter

from config.singleton import singleton
from copy import copy, deepcopy

@singleton
class LoaderSupport:
    def __init__(self):
        loader = TextLoader("prepared_data/greetings.txt", encoding="utf8")
        raw_documents = loader.load()
        # text_splitter = RecursiveCharacterTextSplitter(
        #     chunk_size=1000,
        #     chunk_overlap=200,
        # )
        text_splitter = RecursiveCharacterTextSplitter(
              chunk_size=1000,
              chunk_overlap=200,
        )
        self.documents = text_splitter.split_documents(raw_documents)
        print(f"Total documents: {len(self.documents)}")
        self.memo_dict = {}

    @property
    def get_documents(self):
        return deepcopy(self.documents, self.memo_dict)