import json
from fastapi import APIRouter
from models.chat_request import ChatRequest
from utils.llm import model

router = APIRouter(
    prefix='/chats',
    tags=['chats']
)

@router.post("/suggest-replies")
async def suggest_replies(data: ChatRequest):
    try:
        raw_output = await model.response([data.message])
        # Attempt to parse output if formatted as JSON list
        cleaned = raw_output.strip()
        if cleaned.startswith("[") and cleaned.endswith("]"):
            replies = json.loads(cleaned)
        else:
            replies = [r.strip("- *").strip() for r in cleaned.split("\n") if r.strip()]
    except Exception as e:
        print(f"[suggest-replies] Fallback active: {e}")
        replies = ["Sounds good!", "Got it, thanks!", "Let me get back to you shortly."]

    return {
        "message": data.message,
        "suggestions": replies[:3] if isinstance(replies, list) else [str(replies)]
    }