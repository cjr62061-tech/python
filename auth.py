# STATEMENT: Auth - Kaun Admin hai, kaun nahi
import os
from dotenv import load_dotenv
load_dotenv()

ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "cjr62061@google.com")

def is_admin(email: str) -> bool:
    # STATEMENT: Sirf ye email Admin hai, baaki koi nahi
    return email == ADMIN_EMAIL

async def get_current_user():
    # STATEMENT: Abhi demo ke liye, baad me Firebase se aayega
    return {"email": ADMIN_EMAIL, "name": "Admin"}