from ..utils import now_iso

def handler(query):
    return {"now_utc": now_iso()}

ROUTE = {"path": "/api/v1/time", "endpoint": "time", "required": [], "handler": handler}
