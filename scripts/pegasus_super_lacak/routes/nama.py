from ..utils import get_param

def handler(query):
    nama = get_param(query, "nama", "Contoh")
    return {
        "query_nama": nama,
        "jumlah_temuan": 2,
        "daftar": [
            {"nama": f"{nama} Satu", "domisili": "Kota Contoh"},
            {"nama": f"{nama} Dua", "domisili": "Kota Lain"},
        ],
        "catatan": "Pencarian nama bersifat generik (MOCK)",
    }

ROUTE = {"path": "/api/v1/nama", "endpoint": "nama", "required": ["nama"], "handler": handler}
