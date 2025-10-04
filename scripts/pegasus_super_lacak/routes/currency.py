from ..utils import get_param

def handler(query):
    base = (get_param(query, "base", "USD") or "USD").upper()
    # Nilai kurs fiktif (MOCK)
    rates = {"IDR": 15500.0, "EUR": 0.92, "JPY": 151.0}
    return {"base": base, "rates": rates, "note": "MOCK rates, bukan data nyata"}

ROUTE = {"path": "/api/v1/currency", "endpoint": "currency", "required": [], "handler": handler}
