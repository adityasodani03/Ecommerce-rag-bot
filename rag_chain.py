from typing import List, Optional
from transformers import pipeline

from langchain_core.language_models.llms import LLM
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


class LocalFlanT5(LLM):
    pipe: any

    @property
    def _llm_type(self) -> str:
        return "local_flan_t5"

    def _call(
        self,
        prompt: str,
        stop: Optional[List[str]] = None,
        **kwargs,
    ) -> str:
        out = self.pipe(prompt, max_new_tokens=256)
        return out[0]["generated_text"]


class SimpleRAG:
    def __init__(self, llm: LLM, vectorstore, k: int = 4):
        self.llm = llm
        self.vectorstore = vectorstore
        self.k = k

    def invoke(self, inputs: dict):
        question = inputs.get("question") or inputs.get("query")
        docs = self.vectorstore.similarity_search(question, k=self.k)
        context = "\n\n".join(d.page_content for d in docs)

        prompt = f"Context:\n{context}\n\nQuestion: {question}\n\nAnswer:"
        return {"answer": self.llm.invoke(prompt)}


def get_rag_chain():
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectorstore = Chroma(
        persist_directory="chroma_db",
        embedding_function=embeddings,
    )

    pipe = pipeline(
        "text2text-generation",
        model="google/flan-t5-large"
    )

    llm = LocalFlanT5(pipe=pipe)

    return SimpleRAG(llm=llm, vectorstore=vectorstore)




