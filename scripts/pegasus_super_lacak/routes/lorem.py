from ..utils import get_param

LOREM = (
    "Lorem ipsum dolor sit amet, consectetur adipiscing elit. "
    "Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua."
)

def handler(query):
    paras = int(get_param(query, "paras", 1) or 1)
    paras = max(1, min(paras, 5))
    return {"paragraphs": [LOREM for _ in range(paras)]}

ROUTE = {"path": "/api/v1/lorem", "endpoint": "lorem", "required": [], "handler": handler}
