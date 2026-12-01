"""Запуск: python3 challenge/app.py  ->  http://127.0.0.1:8013 (только localhost)."""
import base64, json
from flask import Flask, request, make_response

app = Flask(__name__)
FLAG = "f13{never_trust_the_client_cookie}"

def load(c):
    try:
        return json.loads(base64.b64decode(c))
    except Exception:
        return None

@app.route("/")
def index():
    s = load(request.cookies.get("session", ""))
    if s is None:
        s = {"user": "guest", "role": "user"}
        r = make_response("<h1>Welcome, guest</h1><p>Only admins can see <a href='/panel'>/panel</a>.</p>")
        r.set_cookie("session", base64.b64encode(json.dumps(s).encode()).decode())
        return r
    return f"<h1>Welcome, {s.get('user')}</h1><p>Your role: {s.get('role')}. Try <a href='/panel'>/panel</a>.</p>"

@app.route("/panel")
def panel():
    s = load(request.cookies.get("session", "")) or {}
    if s.get("role") == "admin":
        return f"<h1>Admin panel</h1><p>{FLAG}</p>"
    return "<h1>403</h1><p>admins only</p>", 403

if __name__ == "__main__":
    app.run("127.0.0.1", 8013)
