# Pegasus-Super-Lacak (Mock API)

Pegasus-Super-Lacak adalah server API mock/stub berbasis Python untuk keperluan demonstrasi, pengujian, dan edukasi. Proyek ini TIDAK terhubung ke basis data atau layanan publik mana pun, dan TIDAK mengembalikan data pribadi yang nyata. Semua respons adalah data contoh (dummy) yang aman.

Penting: Hormati privasi dan hukum setempat. Jangan gunakan untuk aktivitas pelacakan data pribadi atau hal yang melanggar hukum.

## Fitur Endpoint (MOCK)

Semua endpoint menggunakan metode `GET` dan mengembalikan JSON mock:

- `GET /api/v1/nik?nik=...`
- `GET /api/v1/photo-nik?nik=...`
- `GET /api/v1/bpjs?nomor=...`
- `GET /api/v1/kk?nomor=...`
- `GET /api/v1/lokasi?query=...`
- `GET /api/v1/tnkb?plat=...`
- `GET /api/v1/nama?nama=...`
- `GET /api/v1/imei?imei=...`
- `GET /api/v1/ewallet?nomor=...`
- `GET /api/v1/health`
- `GET /api/v1/info`
- `GET /api/v1/time`
- `GET /api/v1/echo?text=...`
- `GET /api/v1/uuid`
- `GET /api/v1/lorem?paras=1..5`
- `GET /api/v1/currency?base=USD`
- `GET /api/v1/weather?city=Jakarta`
- `GET /api/v1/postal?kode=12710`
- `GET /api/v1/provider?nomor=0812xxxxxxx`

Contoh respons (umum):

\`\`\`json
{
  "success": true,
  "message": "OK (MOCK DATA)",
  "data": { "note": "isi berbeda tiap endpoint, semua dummy" },
  "meta": {
    "app": "Pegasus-Super-Lacak",
    "version": "1.0.0",
    "endpoint": "nik",
    "timestamp": "2025-01-01T00:00:00Z",
    "disclaimer": "Ini adalah API MOCK/STUB untuk pengujian dan edukasi. Tidak mengakses data nyata."
  }
}
\`\`\`

## Otorisasi (Opsional)

- Header: `X-API-Key: pegasus`
- atau Query: `?api_key=pegasus`
- Sesuai permintaan, API key boleh dikosongkan atau diisi `pegasus`. Secara default server menerima tanpa key.

Anda bisa mengubah kebijakan di variabel:
- `DEFAULT_API_KEY` (env `PEGASUS_API_KEY`)
- `ALLOW_EMPTY_API_KEY` (True/False) di `scripts/pegasus_super_lacak.py`

## Menjalankan Secara Lokal

1) Pastikan Python 3.9+ tersedia.
2) Jalankan server:

\`\`\`bash
python scripts/pegasus_server.py --host 127.0.0.1 --port 8000
\`\`\`

3) Coba akses:

- http://127.0.0.1:8000/api/v1/nik?nik=0000000000000000
- http://127.0.0.1:8000/api/v1/imei?imei=000000000000000
- dst.

Catatan: Di lingkungan v0 preview, script Python berjalan sebagai utilitas. Untuk penggunaan penuh (server HTTP), unduh ZIP dan jalankan di mesin lokal Anda.

## Catatan Penting & Batasan

- Ini hanya template/mock. Tidak ada koneksi ke layanan pemerintah, operator, atau pihak ketiga.
- Tidak ada scraping atau pengambilan data pribadi.
- Gunakan dengan tanggung jawab dan patuhi hukum privasi/data.

## Metadata Proyek

- Nama alat: Pegasus-Super-Lacak
- Bahasa: Python (standard library `http.server`)
- Versi: 1.0.0
- Lisensi: MIT (opsional, sesuaikan kebutuhan Anda)

## Author

- Author: Letda Kes dr. Muhammad Sobri Maulana, S.Kom, CEH, OSCP, OSCE
- GitHub: https://github.com/sobri3195
- Email: muhammadsobrimaulana31@gmail.com

## Donasi & Sosial

- Donasi: https://lynk.id/muhsobrimaulana
- YouTube: https://www.youtube.com/@muhammadsobrimaulana6013
- Telegram: https://t.me/winlin_exploit
- TikTok: https://www.tiktok.com/@dr.sobri

## Mode Modular (Disarankan)

Selain skrip tunggal, kini tersedia server modular dengan paket `scripts/pegasus_super_lacak/` dan entry point:
- Jalankan:
  \`\`\`bash
  python scripts/pegasus_server.py --host 127.0.0.1 --port 8000
  \`\`\`
- Struktur:
  - scripts/pegasus_super_lacak/
    - app.py, config.py, utils.py
    - routes/ (19 modul endpoint)
