# STATEMENT: World Chat ka Backend - Python + SQLite + Firebase
from fastapi import APIRouter
from pydantic import BaseModel
from database import save_message, get_messages, delete_all_messages
from auth import is_admin

router = APIRouter()

class ChatMessage(BaseModel):
    user_name: str
    user_email: str
    text: str
    image_url: str = ""
    emoji: str = ""

# STATEMENT: Message Bhejo API
@router.post("/send")
async def send_message(msg: ChatMessage):
    # STATEMENT: Gali wala filter - Bura word aaye to rok do
    bad_words = ["gali1", "gali2"]
    for w in bad_words:
        if w in msg.text.lower():
            return {"error": "Gali mat do bhai!"}
    save_message(msg.dict())
    return {"message": "Message Bhej Diya!"}

# STATEMENT: Saare Message Lao API
@router.get("/all")
async def all_messages():
    return {"messages": get_messages()}

# STATEMENT: Pura Chat Delete Karo API - Sirf Admin
@router.delete("/delete-all")
async def delete_chat(admin_email: str):
    if not is_admin(admin_email):
        return {"error": "Sirf Admin kar sakta hai!"}
    delete_all_messages()
    return {"message": "Pura World Chat Delete Ho Gaya!"}

# STATEMENT: WhatsApp Invite API - wa.me link banayega
@router.get("/invite/{phone}")
async def invite(phone: str):
    text = "Hey! Meri site join karo: https://cjr62061-tech.github.io/world-chat-with-snap-world-/"
    link = f"https://wa.me/{phone}?text={text}"
    return {"whatsapp_link": link}