from pydantic import BaseModel
from typing import Dict,List
class GenerationRequestSchema(BaseModel):
    message: List[Dict[str,str]]