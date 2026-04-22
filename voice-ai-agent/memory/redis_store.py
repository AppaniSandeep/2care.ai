import redis
import json
from backend.config import REDIS_URL

r = redis.Redis.from_url(REDIS_URL, decode_responses=True)

def save_session(session_id, data):
    r.set(session_id, json.dumps(data), ex=3600)

def get_session(session_id):
    data = r.get(session_id)
    return json.loads(data) if data else {}