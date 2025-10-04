from ..utils import get_param

def handler(query):
    imei = get_param(query, "imei", "000000000000000")
    return {
        "imei": imei,
        "merk": "PhoneMock",
        "tipe": "X100",
        "status": "VALID (MOCK)",
        "negara_asal": "ID",
        "catatan": "DATA MOCK - BUKAN DATA ASLI",
    }

ROUTE = {"path": "/api/v1/imei", "endpoint": "imei", "required": ["imei"], "handler": handler}
