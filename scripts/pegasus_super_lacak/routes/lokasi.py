from ..utils import get_param

def handler(query):
    q = get_param(query, "query", "Jakarta")
    return {
        "query": q,
        "hasil": [
            {"kode": "31", "nama": "DKI Jakarta", "jenis": "provinsi"},
            {"kode": "3174", "nama": "Jakarta Selatan", "jenis": "kota"},
        ],
        "sumber": "MOCK",
    }

ROUTE = {"path": "/api/v1/lokasi", "endpoint": "lokasi", "required": ["query"], "handler": handler}
