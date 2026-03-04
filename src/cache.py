# src/cache.py

import json
import os

CACHE_FILE = "outputs/llm_cache.json"


def load_cache():
    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, "r") as f:
            return json.load(f)
    return {}


def save_cache(cache):
    with open(CACHE_FILE, "w") as f:
        json.dump(cache, f, indent=2)


def get_cached_result(cache, email_id):
    return cache.get(str(email_id))


def store_cached_result(cache, email_id, result):
    cache[str(email_id)] = result