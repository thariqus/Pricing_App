"""Tiny in-process TTL cache for dashboard aggregates (warehouse is re-synced about every 5 minutes)."""
import json
import threading
import time

TTL_SECONDS = 300
MAX_ENTRIES = 500
_store = {}
_lock = threading.Lock()


def cached(name, params, fn, extra=None):
    """Return fn() cached by (name, params, extra) for TTL_SECONDS."""
    key = f"{name}|{json.dumps(params, sort_keys=True, default=str)}|{extra}"
    now = time.time()
    with _lock:
        hit = _store.get(key)
        if hit and now - hit[0] < TTL_SECONDS:
            return hit[1]
    value = fn()
    with _lock:
        if len(_store) > MAX_ENTRIES:
            _store.clear()
        _store[key] = (now, value)
    return value
