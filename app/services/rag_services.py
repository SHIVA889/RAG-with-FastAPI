"""
RagServices is the service layer tha hold all our core ai 
business logic and connects it to the endpoints 
"""
# It holds core rag workflow
from typing import AsyncGenerator
from langchain_google_genai import GoogleGenerativeAI
from app.schemas.rag import AskResponse, ChunkResponse, RetrieveRespone
from core.exceptions import ConfigurationError
from core.config import settings
from rag.retriever import Retriever
import asyncio


class RagServices:
    def __init__(self, retriever:Retriever, llm:GoogleGenerativeAI):
        self.retriever = retriever
        self.llm = llm

    # used to return the source of the chunks and @static method dont need self
    @staticmethod
    def _to_chunk(docs)->list[ChunkResponse]:
        return [
            ChunkResponse(
                content=d.page_content,
                source = d.metadata.get("source"),
                start_index=d.metadata.get("start_index"),
            )
            for d  in docs
        ]
    
    # used to build the prompt 
    @staticmethod 
    def _build_prompt(question:str, docs)->str:
        context = "\n\n---\n\n".join(
            f"[Source : {d.metadata.get("source","unkown")}]\n {d.page_content}"
            for d in docs
        )
        return (
            "You are a helpful customer & HR support assistant."
            "Answer strictly using the provided context. "
            "If the answer is not in the context,say you don't have that information in provided documents ,friendly .\n\n"
            f"Context:\n{context}\n\n"
            f"Question: {question}"
        )

    # check api key is defined or not 
    def ensure_api_key(self)->None:
        if not settings.API_KEY:
            raise ConfigurationError("API key is not defined / Missing ")
        
    
    # retrieve relevant chunks
    async def retrieve(self, question:str, top_k:int) -> RetrieveRespone:
        docs = await asyncio.to_thread(self.retriever.store.similarity_search,question, k = top_k)
        return RetrieveRespone(question=question,result=self._to_chunk(docs))
        
    # ask llm to generate answer
    async def ask(self, question:str, top_k:int)->AskResponse:
        self.ensure_api_key()
        docs = await asyncio.to_thread(self.retriever.store.similarity_search , question, k = top_k)
        if not docs:
            return AskResponse(
                question=question,
                answer = ["No relavent docs found in the knowledge base"],
                source =[]
            )
        # we build structured prompt after retrieving from func. retrieve()
        prompt=self._build_prompt(question ,docs) # _build_prompt() -> build structure prompt 
        ai_message = await self.llm.ainvoke(prompt)

        if isinstance(ai_message.content, dict):
            asnwer_text = "".join(
                block["text"] for block in ai_message.content if isinstance(block,dict) and "text" in block
            )
        else:
            asnwer_text = str(ai_message.content)

        return AskResponse(
            question = question,
            answer = asnwer_text,
            source = self._to_chunk(docs) # it gets the source of chunks
        )

    async def ask_stream(self, question:str , top_k:int)-> AsyncGenerator[str, None]:
        self.ensure_api_key()
        docs=await asyncio.to_thread(self.retriever.store.similarity_search, question, k=top_k)
        prompt = self._build_prompt(question , docs)
        async for chunk in self.llm.astream(prompt):
            if isinstance(chunk.content, list):
                text = "".join(
                    block["text"] for block in chunk.content if isinstance(block , dict) and "text" in block 
                )
            else:
                text = str(chunk.content) if chunk.content else ""
            
            if text:
                yield text



