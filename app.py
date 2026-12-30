import os
from flask import Flask
import redis

app = Flask(__name__)

REDIS_KEY = os.getenv("REDIS_KEY", "default_key")
r = redis.Redis(host="redis", port=6379, decode_responses=True)

@app.route("/set")
def set_data():
    r.set(REDIS_KEY, "This is stored in Redis!")
    return f"Key '{REDIS_KEY}' set in Redis!"

@app.route("/get")
def get_data():
    val = r.get(REDIS_KEY)
    if val:
        return f"Value for '{REDIS_KEY}': {val}"
    return f"Key '{REDIS_KEY}' not found!", 404

@app.route("/")
def home():
    return "Flask is running"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

