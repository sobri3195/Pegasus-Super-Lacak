from ..utils import get_param

def handler(query):
    nomor = get_param(query, "nomor", "081234567890")
    return {
        "nomor": nomor,
        "provider": "E-Wallet Contoh",
        "status": "AKTIF (MOCK)",
        "saldo_estimasi": 125000,
        "satuan": "IDR",
        "catatan": "DATA MOCK - BUKAN DATA ASLI",
    }

ROUTE = {"path": "/api/v1/ewallet", "endpoint": "ewallet", "required": ["nomor"], "handler": handler}
