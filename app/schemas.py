from pydantic import BaseModel
from typing import Optional, Dict, Any

class ChatRequest(BaseModel):
    prompt: Dict[str, Any]
    session_id: Optional[str] = None
