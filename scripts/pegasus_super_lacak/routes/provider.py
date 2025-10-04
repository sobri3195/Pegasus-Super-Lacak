from ..utils import get_param

def handler(query):
    nomor = get_param(query, "nomor", "081234567890")
    prefix = nomor[:4]
    provider = "ProviderMockA" if prefix.startswith("0812") else "ProviderMockB"
    return {"nomor": nomor, "prefix": prefix, "provider": provider, "note": "MOCK"}

ROUTE = {"path": "/api/v1/provider", "endpoint": "provider", "required": ["nomor"], "handler": handler}
