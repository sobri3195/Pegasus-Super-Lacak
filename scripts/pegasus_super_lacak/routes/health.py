def handler(query):
    return {"status": "healthy", "deps": {"db": "mocked", "cache": "mocked"}}

ROUTE = {"path": "/api/v1/health", "endpoint": "health", "required": [], "handler": handler}
