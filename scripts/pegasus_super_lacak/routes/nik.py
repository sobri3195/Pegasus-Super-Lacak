from ..utils import get_param

def handler(query):
    nik = get_param(query, "nik", "0000000000000000")
    return {
        "nik": nik,
        "nama": "Contoh Nama",
        "tanggal_lahir": "1990-01-01",
        "jenis_kelamin": "L",
        "alamat": "Jl. Contoh No. 123",
        "provinsi": "DKI Jakarta",
        "kota": "Jakarta Selatan",
        "keterangan": "DATA MOCK - BUKAN DATA ASLI",
    }

ROUTE = {"path": "/api/v1/nik", "endpoint": "nik", "required": ["nik"], "handler": handler}
