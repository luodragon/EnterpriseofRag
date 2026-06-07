from fastapi import APIRouter

from pydantic import BaseModel
from app.rag.retriever import retrieve

from app.rag.prompt import build_prompt
from app.llm.deepseek import chat
from app.rag.rag_service import (
rag_chat
)

router = APIRouter()

class ChatRequest(
    BaseModel
):
    question:str



@router.post("/chat")
def chat_api(
    req:ChatRequest
):

    return rag_chat(
        req.question
    )
