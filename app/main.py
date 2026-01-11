from fastapi import FastAPI, HTTPException
from app.schemas import ChatRequest
from app.db import create_session, save_message, get_history
from app.llm import generate_content

app = FastAPI()


@app.post("/chat")
def chat(request: ChatRequest):
    # 1️⃣ Create or reuse session
    session_id = request.session_id or create_session()

    # 2️⃣ Get previous messages
    session = get_history(session_id)
    history = session["messages"] if session else []

    # 3️⃣ Save user message
    save_message(session_id, "user", request.prompt["user_input"])

    # 4️⃣ Generate AI response WITH history
    response = generate_content(request.prompt, history)

    # 5️⃣ Save AI response
    save_message(session_id, "assistant", response)

    return {
        "session_id": session_id,
        "response": response
    }


@app.get("/history/{session_id}")
def history(session_id: str):
    session = get_history(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return session
