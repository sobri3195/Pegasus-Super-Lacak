from ..utils import get_param

def handler(query):
    text = get_param(query, "text", "hello")
    return {"echo": text}

ROUTE = {"path": "/api/v1/echo", "endpoint": "echo", "required": ["text"], "handler": handler}
