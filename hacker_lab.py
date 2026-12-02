# =================================================================
# STATEMENT: ETHICAL HACKER LAB - Sirf Apni Site Ke Liye
# STATEMENT: Ye code batayega - Teri site me kaha kamzori hai
# =================================================================

import socket
import requests

# =================================================================
# STATEMENT: 1. PORT SCANNER - Kaun se darwaze khule hai, check karo
# STATEMENT: Jaise ghar ke darwaze check karte hai, kaunsa khula hai
# =================================================================
def scan_ports(target="127.0.0.1"):
    print(f"Scanning {target} - Apni Site Ke Port Check Kar Rahe Hai...")
    # STATEMENT: Common Port - 80=Website, 443=Secure Website, 8000=Python, 22=SSH
    ports = [80, 443, 8000, 22, 3306, 5432]
    for port in ports:
        s = socket.socket()
        s.settimeout(1)
        # STATEMENT: Port khula hai ya band, try karo
        result = s.connect_ex((target, port))
        if result == 0:
            print(f"Port {port} - KHULA HAI ⚠️ - Isko band karo agar kaam ka nahi hai")
        else:
            print(f"Port {port} - BAND HAI ✅ - Safe Hai")
        s.close()

scan_ports("127.0.0.1")  # STATEMENT: Sirf apne laptop pe chalao

# =================================================================
# STATEMENT: 2. WEBSITE HEADER CHECKER - Site Secure hai ya nahi?
# =================================================================
def check_site_security(url="http://localhost:8000"):
    print(f"Checking {url}...")
    try:
        r = requests.get(url, timeout=5)
        # STATEMENT: X-Content-Type-Options hai kya?
        if "X-Content-Type-Options" not in r.headers:
            print("⚠️ Kamzori Mili: X-Content-Type-Options nahi hai")
        else:
            print("✅ X-Content-Type-Options Hai - Safe")
        
        # STATEMENT: HTTPS hai ya HTTP?
        if url.startswith("http://"):
            print("⚠️ Kamzori Mili: HTTP hai, HTTPS lagao")
        else:
            print("✅ HTTPS Hai - Safe")
    except Exception as e:
        print(f"Site nahi khuli: {e}")

check_site_security()

# =================================================================
# STATEMENT: 3. WEAK PASSWORD TESTER - Apne Password ka Test
# STATEMENT: Hacker 1000 Common Password try karta hai, hum pehle test kar lenge
# =================================================================
def test_common_passwords(my_password: str):
    # STATEMENT: Duniya ke sabse common password, jo Hacker pehle try karta hai
    common = ["123456", "password", "12345678", "qwerty", "admin", "12345", "letmein"]
    if my_password in common:
        return "🚨 Bhai ye Password to Hacker ko pehle se pata hai! Abhi badlo!"
    return "✅ Tera Password Common List me nahi hai - Thoda Safe Hai"

print(test_common_passwords("123456"))
print(test_common_passwords("World@1234Chat"))