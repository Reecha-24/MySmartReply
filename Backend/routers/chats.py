from fastapi import APIRouter, Depends, HTTPException
from models.chat_request import ChatRequest
from ml_rag.retrieval import get_reply_suggestion
router = APIRouter(
    prefix='/chats',
    tags=['chats']
)
@router.post("/suggest-replies")
async def suggest_rplies(data:ChatRequest):
    replies=get_reply_suggestion(data.message)
    return {
        "message":data.message,
        "suggestions":replies
    }