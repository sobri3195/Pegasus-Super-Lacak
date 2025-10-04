from ..utils import get_param

def handler(query):
    kode = get_param(query, "kode", "12710")
    return {"kode_pos": kode, "kecamatan": "Kebayoran Baru", "kota": "Jakarta Selatan", "note": "MOCK"}

ROUTE = {"path": "/api/v1/postal", "endpoint": "postal", "required": ["kode"], "handler": handler}
