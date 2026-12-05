from fastapi import Depends, Request
from langchain_google_genai import ChatGoogleGenerativeAI

from app.services.rag_services import RagServices
from rag.retriever import Retriever

def get_retriever(request : Request)-> Retriever:
    return request.app.state.retriever

def get_llm(request:Request)->ChatGoogleGenerativeAI:
    return request.app.state.llm

def get_rag_service(
    Retriever:Retriever = Depends(get_retriever),
    llm:ChatGoogleGenerativeAI = Depends(get_llm)
) -> RagServices:
    return RagServices(Retriever, llm)


