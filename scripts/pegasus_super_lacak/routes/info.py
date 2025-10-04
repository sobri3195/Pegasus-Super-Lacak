from ..config import APP_NAME, APP_VERSION

def handler(query):
    return {"name": APP_NAME, "version": APP_VERSION, "type": "mock-api", "mode": "modular"}

ROUTE = {"path": "/api/v1/info", "endpoint": "info", "required": [], "handler": handler}
