# STATEMENT: Ye main file hai - Poori site yahi se chalegi
# STATEMENT: FastAPI = Python ka sabse tez aur professional framework

import os
from fastapi import FastAPI, Request, Depends, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

# STATEMENT: .env file se saari Key utha raha hu
load_dotenv()

# STATEMENT: Apne saare module import kar raha hu
from auth import get_current_user, is_admin
from webrtc import router as webrtc_router
from chat import router as chat_router
from games import router as games_router
from animation import router as animation_router
from database import init_db

# STATEMENT: App banao - Yehi teri site ka naam hai
app = FastAPI(
    title="World Chat with Snap World",
    description="Canva + WhatsApp + Game + Animation + WebRTC - Sab Python se",
    version="1.0.0"
)

# STATEMENT: CORS - Taaki teri site kahi se bhi khul sake, mobile se bhi
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# STATEMENT: Database banayo - Pehli baar chalega to table ban jayenge
init_db()

# STATEMENT: Saare Router jodo - Alag-alag kaam alag file me hai
app.include_router(webrtc_router, prefix="/api/webrtc", tags=["WebRTC"])
app.include_router(chat_router, prefix="/api/chat", tags=["Chat"])
app.include_router(games_router, prefix="/api/games", tags=["Games"])
app.include_router(animation_router, prefix="/api/animation", tags=["Animation"])

# STATEMENT: Frontend serve karo - static/index.html wali site
app.mount("/static", StaticFiles(directory="static"), name="static")

# STATEMENT: Home Page - Jab koi site kholega to ye dikhega
@app.get("/", response_class=HTMLResponse)
async def home():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()

# STATEMENT: Health Check - Site zinda hai ya nahi, ye batayega
@app.get("/api/health")
async def health():
    return {"status": "OK", "message": "World Chat Server Chal Raha Hai", "admin": os.getenv("ADMIN_EMAIL")}

# STATEMENT: Admin Panel - Sirf cjr62061@google.com ke liye
@app.get("/api/admin")
async def admin_panel(user: dict = Depends(get_current_user)):
    if not is_admin(user["email"]):
        raise HTTPException(status_code=403, detail="Sirf Admin ja sakta hai!")
    return {"message": "Welcome Admin 👑", "user": user}

# STATEMENT: Server chalao - uvicorn se
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)