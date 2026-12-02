# STATEMENT: WebRTC ka Signaling Server - Python se
# STATEMENT: Signaling matlab 2 logo ko milana, baaki video seedha jayega

from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict
import uuid

router = APIRouter()

# STATEMENT: Saare Room yaha memory me rahenge
rooms: Dict[str, dict] = {}

class OfferModel(BaseModel):
    type: str
    sdp: str

class RoomCreate(BaseModel):
    user_id: str
    user_name: str

# STATEMENT: Room Banao API
@router.post("/create-room")
async def create_room(data: RoomCreate):
    room_id = str(uuid.uuid4())[:6]  # STATEMENT: Chhota Room ID - jaise 123456
    rooms[room_id] = {"host": data.user_id, "host_name": data.user_name, "offer": None, "answer": None, "guests": []}
    return {"room_id": room_id, "message": "Room Ban Gaya!", "share_link": f"https://cjr62061-tech.github.io/world-chat-with-snap-world-/?room={room_id}"}

# STATEMENT: Offer Bhejo API - Host ka Offer save karo
@router.post("/room/{room_id}/offer")
async def save_offer(room_id: str, offer: OfferModel):
    if room_id not in rooms:
        return {"error": "Room nahi mila"}
    rooms[room_id]["offer"] = offer.dict()
    return {"message": "Offer Save Ho Gaya"}

# STATEMENT: Offer Lo API - Guest Offer lega
@router.get("/room/{room_id}/offer")
async def get_offer(room_id: str):
    return {"offer": rooms.get(room_id, {}).get("offer")}

# STATEMENT: Answer Bhejo API - Guest ka Answer save karo
@router.post("/room/{room_id}/answer")
async def save_answer(room_id: str, answer: OfferModel):
    rooms[room_id]["answer"] = answer.dict()
    return {"message": "Answer Save Ho Gaya"}

# STATEMENT: Answer Lo API - Host Answer lega
@router.get("/room/{room_id}/answer")
async def get_answer(room_id: str):
    return {"answer": rooms.get(room_id, {}).get("answer")}

# STATEMENT: Room List - Kitne Room chal rahe hai
@router.get("/rooms")
async def list_rooms():
    return {"total_rooms": len(rooms), "rooms": list(rooms.keys())}