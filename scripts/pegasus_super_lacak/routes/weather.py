from ..utils import get_param

def handler(query):
    city = get_param(query, "city", "Jakarta")
    return {
        "city": city,
        "temp_c": 30.2,
        "condition": "Partly Cloudy (MOCK)",
        "humidity": 70,
        "note": "Data cuaca mock",
    }

ROUTE = {"path": "/api/v1/weather", "endpoint": "weather", "required": [], "handler": handler}
