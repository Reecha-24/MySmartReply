from fastapi import APIRouter, Depends, HTTPException
from schemas.generation_request import GenerationRequestSchema
from utils.llm import model
router = APIRouter(
    prefix='/generation',
    tags=['generation']
)
@router.post('/generate')
async def generate_responses(req:GenerationRequestSchema):
    message=[]
    for i in req:
        message.append(i.text)
    return model.response(message)


