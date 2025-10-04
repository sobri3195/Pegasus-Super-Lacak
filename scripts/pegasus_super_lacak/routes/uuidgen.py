import uuid

def handler(query):
    return {"uuid": str(uuid.uuid4())}

ROUTE = {"path": "/api/v1/uuid", "endpoint": "uuid", "required": [], "handler": handler}
