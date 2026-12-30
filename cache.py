
import os
import json
import hashlib
import redis
from dotenv import load_dotenv

load_dotenv()

CACHE_TTL = 86400  # 24 hours

client = None

try:
    client = redis.Redis(
        host=os.getenv("REDIS_HOST"),
        port=int(os.getenv("REDIS_PORT")),
        username=os.getenv("REDIS_USERNAME"),
        password=os.getenv("REDIS_PASSWORD"),
        decode_responses=True,
        socket_connect_timeout=5,
        socket_timeout=5
    )

    client.ping()
    print("Redis connected successfully!")

except Exception as e:
    print("Redis connection failed!")
    print("Error:", repr(e))
    client = None


def create_cache_key(expense_description):

    normalized = expense_description.strip().lower()

    hashed = hashlib.sha256(
        normalized.encode("utf-8")
    ).hexdigest()

    return f"expense:{hashed}"


def get_cached_result(expense_description):

    if client is None:
        return None

    try:
        key = create_cache_key(expense_description)
        cached_data = client.get(key)

        if cached_data:
            print("Cache HIT")
            return json.loads(cached_data)

        print("Cache MISS")
        return None

    except (redis.RedisError, json.JSONDecodeError):
        return None


def set_cached_result(expense_description, result):

    if client is None:
        return

    try:
        key = create_cache_key(expense_description)

        client.setex(
            key,
            CACHE_TTL,
            json.dumps(result)
        )

    except redis.RedisError:
        print("Could not save result to Redis.")
