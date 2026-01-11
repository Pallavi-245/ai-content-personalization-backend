import os
import uuid
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"))
db = client["ai_content_db"]
sessions = db["sessions"]


def create_session():
    session_id = str(uuid.uuid4())
    sessions.insert_one({
        "session_id": session_id,
        "messages": []
    })
    return session_id


def save_message(session_id, role, content):
    sessions.update_one(
        {"session_id": session_id},
        {"$push": {
            "messages": {
                "role": role,
                "content": content
            }
        }}
    )


def get_history(session_id):
    session = sessions.find_one(
        {"session_id": session_id},
        {"_id": 0}
    )
    return session
