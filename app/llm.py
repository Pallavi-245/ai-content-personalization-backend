import os
from dotenv import load_dotenv
from google import genai
from app.prompts import USE_CASE_PROMPTS

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def generate_content(prompt_json: dict, history: list) -> str:
    instruction = prompt_json.get("instruction")
    user_input = prompt_json.get("user_input")
    use_case = prompt_json.get("use_case")

    # 🔹 Build context from history
    history_text = ""
    for msg in history:
        history_text += f"{msg['role'].capitalize()}: {msg['content']}\n"

    prompt_text = f"""
You are an AI assistant.

Use Case: {use_case}
Instruction:
{instruction}

Conversation so far:
{history_text}

User:
{user_input}
"""

    response = client.models.generate_content(
        model="models/gemini-flash-latest",
    contents=prompt_text
    )

    return response.text
