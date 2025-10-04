#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Pegasus-Super-Lacak (Mock API)
Author: Letda Kes dr. Muhammad Sobri Maulana, S.Kom, CEH, OSCP, OSCE
GitHub: https://github.com/sobri3195
Contact: muhammadsobrimaulana31@gmail.com

Catatan penting:
- Server ini HANYA mock/stub untuk demonstrasi dan pengujian.
- TIDAK terhubung ke sumber data nyata dan TIDAK mengembalikan data pribadi riil.
- Jangan gunakan untuk pelacakan atau pengumpulan data pribadi yang melanggar hukum.
"""

from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import argparse
import json
import os
import sys
from datetime import datetime

APP_NAME = "Pegasus-Super-Lacak"
APP_VERSION = "1.0.0"
DEFAULT_API_KEY = os.getenv("PEGASUS_API_KEY", "pegasus")  # API bisa kosong atau 'pegasus'
ALLOW_EMPTY_API_KEY = True

def ok(msg, data=None, meta=None):
    return {
        "success": True,
        "message": msg,
        "data": data or {},
        "meta": meta or {},
    }

def err(msg, code="bad_request", details=None):
    return {
        "success": False,
        "error": {"code": code, "message": msg, "details": details or {}},
        "meta": {},
    }

def get_param(query_map, key, default=None):
    vals = query_map.get(key)
    if not vals:
        return default
    if isinstance(vals, list):
        return vals[0]
    return vals

def now_iso():
    return datetime.utcnow().isoformat() + "Z"

def build_meta(endpoint):
    return {
        "app": APP_NAME,
        "version": APP_VERSION,
        "endpoint": endpoint,
        "timestamp": now_iso(),
        "disclaimer": "Ini adalah API MOCK/STUB untuk pengujian dan edukasi. Tidak mengakses data nyata.",
    }

def cors_headers(handler):
    handler.send_header("Access-Control-Allow-Origin", "*")
    handler.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
    handler.send_header("Access-Control-Allow-Headers", "Content-Type, X-API-Key, Authorization")

def is_authorized(handler, query):
    """
    Kebijakan:
    - Jika ALLOW_EMPTY_API_KEY = True => Tidak perlu API key (diizinkan).
    - Jika ingin key: terima 'pegasus' (DEFAULT_API_KEY) via header 'X-API-Key' atau query param 'api_key'.
    """
    if ALLOW_EMPTY_API_KEY:
        return True

    header_key = handler.headers.get("X-API-Key", "").strip()
    query_key = (get_param(query, "api_key") or "").strip()
    effective_key = header_key or query_key
    if effective_key == "" and DEFAULT_API_KEY == "":
        return True
    return effective_key == DEFAULT_API_KEY

def mock_data_for(endpoint, query):
    """
    Kembalikan data contoh aman untuk setiap endpoint.
    Tidak ada data pribadi nyata. Semua nilai fiktif.
    """
    if endpoint == "nik":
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
    if endpoint == "photo-nik":
        nik = get_param(query, "nik", "0000000000000000")
        return {
            "nik": nik,
            "photo_url": "https://via.placeholder.com/256?text=KTP+Photo+Mock",
            "note": "Gambar contoh (placeholder), bukan foto asli",
        }
    if endpoint == "bpjs":
        nomor = get_param(query, "nomor", "0000000000000")
        return {
            "nomor_bpjs": nomor,
            "status": "AKTIF (MOCK)",
            "faskes": "Faskes Contoh",
            "kelas": "Kelas 2",
            "keterangan": "DATA MOCK - BUKAN DATA ASLI",
        }
    if endpoint == "kk":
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
    if endpoint == "lokasi":
        q = get_param(query, "query", "Jakarta")
        return {
            "query": q,
            "hasil": [
                {"kode": "31", "nama": "DKI Jakarta", "jenis": "provinsi"},
                {"kode": "3174", "nama": "Jakarta Selatan", "jenis": "kota"},
            ],
            "sumber": "MOCK",
        }
    if endpoint == "tnkb":
        plat = get_param(query, "plat", "B 1234 ABC")
        return {
            "plat": plat,
            "merek": "Contoh Motors",
            "model": "Sedan X",
            "tahun": 2020,
            "warna": "Hitam",
            "samsat": "Samsat Contoh",
            "keterangan": "DATA MOCK - BUKAN DATA ASLI",
        }
    if endpoint == "nama":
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
    if endpoint == "imei":
        imei = get_param(query, "imei", "000000000000000")
        return {
            "imei": imei,
            "merk": "PhoneMock",
            "tipe": "X100",
            "status": "VALID (MOCK)",
            "negara_asal": "ID",
            "catatan": "DATA MOCK - BUKAN DATA ASLI",
        }
    if endpoint == "ewallet":
        nomor = get_param(query, "nomor", "081234567890")
        return {
            "nomor": nomor,
            "provider": "E-Wallet Contoh",
            "status": "AKTIF (MOCK)",
            "saldo_estimasi": 125000,
            "satuan": "IDR",
            "catatan": "DATA MOCK - BUKAN DATA ASLI",
        }
    return {"note": "no data"}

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

        # Healthcheck & info
        if parsed.path == "/" or parsed.path == "/api" or parsed.path == "/api/v1":
            payload = ok(
                f"{APP_NAME} is running (MOCK)",
                data={
                    "endpoints": [
                        "/api/v1/nik?nik=",
                        "/api/v1/photo-nik?nik=",
                        "/api/v1/bpjs?nomor=",
                        "/api/v1/kk?nomor=",
                        "/api/v1/lokasi?query=",
                        "/api/v1/tnkb?plat=",
                        "/api/v1/nama?nama=",
                        "/api/v1/imei?imei=",
                        "/api/v1/ewallet?nomor=",
                    ],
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

        # Routing
        routes = {
            "/api/v1/nik": ("nik", ["nik"]),
            "/api/v1/photo-nik": ("photo-nik", ["nik"]),
            "/api/v1/bpjs": ("bpjs", ["nomor"]),
            "/api/v1/kk": ("kk", ["nomor"]),
            "/api/v1/lokasi": ("lokasi", ["query"]),
            "/api/v1/tnkb": ("tnkb", ["plat"]),
            "/api/v1/nama": ("nama", ["nama"]),
            "/api/v1/imei": ("imei", ["imei"]),
            "/api/v1/ewallet": ("ewallet", ["nomor"]),
        }

        if parsed.path not in routes:
            return self._send_json(404, err("Endpoint tidak ditemukan", code="not_found"))

        endpoint, required_params = routes[parsed.path]

        # Auth check (opsional sesuai kebijakan)
        if not is_authorized(self, query):
            return self._send_json(401, err("Unauthorized: API key salah atau tidak diset", code="unauthorized"))

        # Validasi parameter wajib
        missing = [p for p in required_params if not get_param(query, p)]
        if missing:
            return self._send_json(400, err("Parameter wajib hilang", details={"missing": missing}))

        # Beri respons mock aman
        data = mock_data_for(endpoint, query)
        payload = ok("OK (MOCK DATA)", data=data, meta=build_meta(endpoint))
        return self._send_json(200, payload)

def main():
    parser = argparse.ArgumentParser(description=f"{APP_NAME} (Mock API)")
    parser.add_argument("--host", default=os.getenv("HOST", "127.0.0.1"))
    parser.add_argument("--port", type=int, default=int(os.getenv("PORT", "8000")))
    args = parser.parse_args()

    server = HTTPServer((args.host, args.port), Handler)
    print(f"[{APP_NAME}] v{APP_VERSION} running at http://{args.host}:{args.port}")
    print("Disclaimer: Ini API MOCK. Tidak mengakses data nyata.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down...")
        server.server_close()
        sys.exit(0)

if __name__ == "__main__":
    main()
