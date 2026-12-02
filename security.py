# =================================================================
# STATEMENT: CYBER SECURITY DEFENCE SYSTEM
# STATEMENT: Ye file teri site ko Hacker se bachayegi
# STATEMENT: Banane wala: Admin - cjr62061@google.com
# =================================================================

import hashlib
import re
import time
import os
from collections import defaultdict

# =================================================================
# STATEMENT: 1. PASSWORD CHECKER - Kamzor Password ko rokega
# STATEMENT: Hacker sabse pehle kamzor password try karta hai
# =================================================================
def check_password(password: str):
    # STATEMENT: Password kitna lamba hai, check karo
    if len(password) < 8:
        return {"safe": False, "reason": "Password bahut chhota hai! Kam se kam 8 word ka rakho"}
    
    # STATEMENT: Kya isme Capital Letter hai?
    if not re.search(r"[A-Z]", password):
        return {"safe": False, "reason": "Ek bada letter (A-Z) daalo"}
    
    # STATEMENT: Kya isme Number hai?
    if not re.search(r"[0-9]", password):
        return {"safe": False, "reason": "Ek Number daalo - jaise 123"}
    
    # STATEMENT: Kya isme Symbol hai? - @ # $
    if not re.search(r"[@#$!%*?&]", password):
        return {"safe": False, "reason": "Ek Symbol daalo - jaise @ # $"}
    
    # STATEMENT: Sab sahi hai, to Password Strong hai
    return {"safe": True, "reason": "Password Ekdum Strong Hai! Hacker nahi tod payega"}

# STATEMENT: Test karo
print(check_password("1234"))  # Kamzor
print(check_password("World@1234Chat"))  # Strong

# =================================================================
# STATEMENT: 2. HACKER ATTACK DETECTOR - Brute Force Rokne Wala
# STATEMENT: Agar koi 5 baar galat password daale, to usko BLOCK kar do
# =================================================================
login_attempts = defaultdict(list)  # STATEMENT: Kisne kitni baar try kiya, yaha save hoga
blocked_ips = set()  # STATEMENT: Block kiye hue Hacker ke IP yaha rahenge

def is_blocked(ip: str):
    # STATEMENT: Kya ye IP pehle se Block hai?
    if ip in blocked_ips:
        return True
    return False

def login_check(ip: str, password: str, real_password: str):
    # STATEMENT: Pehle check karo, kahi ye Hacker Block to nahi hai
    if is_blocked(ip):
        return {"success": False, "message": "Tu Block Hai! 1 Ghante baad try kar"}
    
    # STATEMENT: Password sahi hai ya galat
    if password == real_password:
        login_attempts[ip] = []  # STATEMENT: Sahi hai to purani galtiya maaf
        return {"success": True, "message": "Welcome! Login Ho Gaya"}
    else:
        # STATEMENT: Galat hai to uski galti note kar lo
        login_attempts[ip].append(time.time())
        # STATEMENT: Agar 5 baar galat kiya, to BLOCK kar do
        if len(login_attempts[ip]) >= 5:
            blocked_ips.add(ip)
            return {"success": False, "message": "5 Baar Galat Kiya! Tu Hacker Lag Raha Hai, Block Kar Diya!"}
        return {"success": False, "message": f"Galat Password! {5 - len(login_attempts[ip])} chance bache hai"}

# STATEMENT: Test karo - Hacker ka attack
print(login_check("192.168.1.10", "galat", "sahi123"))
print(login_check("192.168.1.10", "galat", "sahi123"))
print(login_check("192.168.1.10", "galat", "sahi123"))
print(login_check("192.168.1.10", "galat", "sahi123"))
print(login_check("192.168.1.10", "galat", "sahi123"))  # Yaha Block ho jayega

# =================================================================
# STATEMENT: 3. SQL INJECTION SE BACHAV - Hacker ka sabse bada hathiyar
# STATEMENT: Hacker likhta hai: ' OR '1'='1 - Isse wo bina password ke ghus jata hai
# STATEMENT: Hum isko rokne ke liye input saaf karenge
# =================================================================
def clean_input(user_input: str):
    # STATEMENT: Khatarnak word hai kya, check karo
    dangerous = ["'", '"', ";", "--", "DROP", "DELETE", "OR 1=1", "SELECT *"]
    for word in dangerous:
        if word.lower() in user_input.lower():
            return {"safe": False, "message": f"Hacker Wala Word Mila: {word} - Block Kar Diya!"}
    # STATEMENT: Sab saaf hai
    return {"safe": True, "clean_text": user_input}

print(clean_input("Hello bhai"))
print(clean_input("' OR '1'='1"))  # Hacker wala

# =================================================================
# STATEMENT: 4. XSS ATTACK SE BACHAV - Hacker Script daalta hai
# STATEMENT: Hacker likhta hai: <script>alert('hack')</script>
# STATEMENT: Hum < > ko hata denge, taaki script na chale
# =================================================================
def clean_xss(text: str):
    # STATEMENT: < aur > ko badal do, taaki browser usko code na samjhe
    text = text.replace("<", "&lt;").replace(">", "&gt;")
    text = text.replace("script", "BLOCKED")
    return text

print(clean_xss("<script>alert('hack')</script>"))

# =================================================================
# STATEMENT: 5. FILE SCANNER - Koi Virus wali file upload to nahi kar raha?
# =================================================================
def check_file(filename: str):
    # STATEMENT: Sirf ye file allowed hai, baaki sab Block
    allowed = [".jpg", ".png", ".jpeg", ".gif", ".webp"]
    # STATEMENT: File ka naam se uska type nikalo
    ext = os.path.splitext(filename)[1].lower()
    if ext not in allowed:
        return {"safe": False, "message": f"{ext} wali file allowed nahi hai! Virus ho sakta hai"}
    return {"safe": True, "message": "File Safe Hai"}

print(check_file("photo.jpg"))
print(check_file("virus.exe"))  # Hacker wali file

# =================================================================
# STATEMENT: 6. PASSWORD KO HASH KARO - Asli Password kabhi save mat karo
# STATEMENT: Hacker agar Database chura bhi le, to usko Hash dikhega, Password nahi
# =================================================================
def hash_password(password: str):
    # STATEMENT: SHA256 se Password ko Hash me badal do
    hashed = hashlib.sha256(password.encode()).hexdigest()
    return hashed

print("Asli Password: World@123")
print("Hash Password:", hash_password("World@123"))
# STATEMENT: Hash ko dekh ke koi wapas Password nahi nikal sakta