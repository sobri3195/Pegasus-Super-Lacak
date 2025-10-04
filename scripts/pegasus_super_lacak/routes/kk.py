from ..utils import get_param

def handler(query):
    nomor = get_param(query, "nomor", "0000000000000000")
    return {
        "nomor_kk": nomor,
        "kepala_keluarga": "Contoh Kepala Keluarga",
        "anggota": [
            {"nama": "Contoh A", "hubungan": "Kepala Keluarga"},
            {"nama": "Contoh B", "hubungan": "Istri"},
        ],
        "keterangan": "DATA MOCK - BUKAN DATA ASLI",
    }

ROUTE = {"path": "/api/v1/kk", "endpoint": "kk", "required": ["nomor"], "handler": handler}
