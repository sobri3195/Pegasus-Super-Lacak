from ..utils import get_param

def handler(query):
    plat = get_param(query, "plat", "B 1234 ABC")
    return {
        "plat": plat,
        "merek": "Contoh Motors",
        "model": "Sedan X",
        "tahun": 2020,
        "warna": "Hitam",
        "samsat": "Samsat Contoh",
        "keterangan": "DATA MOCK - BUKAN DATA ASLI",
    }

ROUTE = {"path": "/api/v1/tnkb", "endpoint": "tnkb", "required": ["plat"], "handler": handler}
