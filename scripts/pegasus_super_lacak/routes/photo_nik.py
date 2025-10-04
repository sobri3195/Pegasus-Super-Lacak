from ..utils import get_param

def handler(query):
    nik = get_param(query, "nik", "0000000000000000")
    return {
        "nik": nik,
        "photo_url": "https://via.placeholder.com/256?text=KTP+Photo+Mock",
        "note": "Gambar contoh (placeholder), bukan foto asli",
    }

ROUTE = {"path": "/api/v1/photo-nik", "endpoint": "photo-nik", "required": ["nik"], "handler": handler}
