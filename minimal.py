import jwt
import datetime

SECRET_KEY = "123"

payload = {
    "user_id": 101,
    "role": "admin",
    "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=10),
    "iat": datetime.datetime.utcnow()
}

token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")

print("Generated Token:\n", token)