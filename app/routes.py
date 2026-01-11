from fastapi import APIRouter
from app.schemas import GenerateRequest
from app.prompt_builder import build_prompt
from app.gemini_client import generate_content
from app.models import save_chat, get_chat_history

router = APIRouter()

@router.post("/generate")
def generate(req: GenerateRequest):
    prompt = build_prompt(req.use_case, req.user_input)

    if not prompt:
        return {"error": "Invalid use case"}

    response = generate_content(prompt)
    save_chat(req.session_id, req.use_case, req.user_input, response)

    return {"response": response}

@router.get("/history/{session_id}")
def history(session_id: str):
    return get_chat_history(session_id)
