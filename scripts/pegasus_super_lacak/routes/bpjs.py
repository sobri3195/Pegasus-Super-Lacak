from ..utils import get_param

def handler(query):
    nomor = get_param(query, "nomor", "0000000000000")
    return {
        "nomor_bpjs": nomor,
        "status": "AKTIF (MOCK)",
        "faskes": "Faskes Contoh",
        "kelas": "Kelas 2",
        "keterangan": "DATA MOCK - BUKAN DATA ASLI",
    }

ROUTE = {"path": "/api/v1/bpjs", "endpoint": "bpjs", "required": ["nomor"], "handler": handler}
