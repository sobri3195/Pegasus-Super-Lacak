from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import argparse
import json
import sys

from .config import APP_NAME, APP_VERSION, DEFAULT_API_KEY, ALLOW_EMPTY_API_KEY, DEFAULT_HOST, DEFAULT_PORT
from .utils import ok, err, cors_headers, is_authorized, get_param, build_meta
from .routes import ROUTES

class Handler(BaseHTTPRequestHandler):
    def _send_json(self, status_code, payload):
        self.send_response(status_code)
        cors_headers(self)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8"))

    def do_OPTIONS(self):
        self.send_response(204)
        cors_headers(self)
        self.end_headers()

    def do_GET(self):
        parsed = urlparse(self.path)
        query = parse_qs(parsed.query)

        if parsed.path in ("/", "/api", "/api/v1"):
            payload = ok(
                f"{APP_NAME} is running (MOCK, modular)",
                data={
                    "endpoints": list(ROUTES.keys()),
                    "auth": {
                        "header": "X-API-Key (opsional)",
                        "query": "api_key (opsional)",
                        "accepted_value": DEFAULT_API_KEY,
                        "allow_empty": ALLOW_EMPTY_API_KEY,
                    },
                },
                meta=build_meta("root"),
            )
            return self._send_json(200, payload)

        route = ROUTES.get(parsed.path)
        if not route:
            return self._send_json(404, err("Endpoint tidak ditemukan", code="not_found"))

        if not is_authorized(self.headers, query):
            return self._send_json(401, err("Unauthorized: API key salah atau tidak diset", code="unauthorized"))

        missing = [p for p in route["required"] if not get_param(query, p)]
        if missing:
            return self._send_json(400, err("Parameter wajib hilang", details={"missing": missing}))

        data = route["handler"](query)
        return self._send_json(200, ok("OK (MOCK DATA)", data=data, meta=build_meta(route["endpoint"])))

def main():
    parser = argparse.ArgumentParser(description=f"{APP_NAME} {APP_VERSION} (Mock API - Modular)")
    parser.add_argument("--host", default=DEFAULT_HOST)
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    args = parser.parse_args()

    server = HTTPServer((args.host, args.port), Handler)
    print(f"[{APP_NAME}] v{APP_VERSION} running at http://{args.host}:{args.port}")
    print("Disclaimer: Ini API MOCK. Tidak mengakses data nyata. Modular build.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down...")
        server.server_close()
        sys.exit(0)
