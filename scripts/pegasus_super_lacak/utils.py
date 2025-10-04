from datetime import datetime

from .config import APP_NAME, APP_VERSION, DEFAULT_API_KEY, ALLOW_EMPTY_API_KEY

def ok(msg, data=None, meta=None):
    return {"success": True, "message": msg, "data": data or {}, "meta": meta or {}}

def err(msg, code="bad_request", details=None):
    return {"success": False, "error": {"code": code, "message": msg, "details": details or {}}, "meta": {}}

def get_param(query_map, key, default=None):
    vals = query_map.get(key)
    if not vals:
        return default
    if isinstance(vals, list):
        return vals[0]
    return vals

def now_iso():
    return datetime.utcnow().isoformat() + "Z"

def build_meta(endpoint):
    return {
        "app": APP_NAME,
        "version": APP_VERSION,
        "endpoint": endpoint,
        "timestamp": now_iso(),
        "disclaimer": "Ini adalah API MOCK/STUB untuk pengujian dan edukasi. Tidak mengakses data nyata.",
    }

def cors_headers(handler):
    handler.send_header("Access-Control-Allow-Origin", "*")
    handler.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
    handler.send_header("Access-Control-Allow-Headers", "Content-Type, X-API-Key, Authorization")

def is_authorized(headers, query):
    if ALLOW_EMPTY_API_KEY:
        return True
    header_key = (headers.get("X-API-Key") or "").strip()
    query_key = (get_param(query, "api_key") or "").strip()
    effective_key = header_key or query_key
    if effective_key == "" and DEFAULT_API_KEY == "":
        return True
    return effective_key == DEFAULT_API_KEY
