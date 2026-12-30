import json

import redis

from app.config import settings

client = redis.from_url(settings.redis_url, decode_responses=True, socket_connect_timeout=1)


def cache_get(key):
    try:
        value = client.get(key)
        return json.loads(value) if value else None
    except redis.RedisError:
        return None


def cache_set(key, value):
    try:
        client.set(key, json.dumps(value), ex=settings.cache_seconds)
    except redis.RedisError:
        pass


def cache_delete(key):
    try:
        client.delete(key)
    except redis.RedisError:
        pass
