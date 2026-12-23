# PPDB PKBM System

Sistem Penerimaan Peserta Didik Baru (PPDB) untuk PKBM (Pusat Kegiatan
Belajar Masyarakat), dibangun dengan Django 5 dan PostgreSQL. Calon siswa
mendaftar langsung lewat formulir publik tanpa akun, membayar biaya
pendaftaran lewat Midtrans, lalu staf memverifikasi berkas dari dashboard.

Program yang didukung: Paket A (setara SD), Paket B (setara SMP), dan
Paket C (setara SMA).

## Fitur

- Pendaftaran publik dengan upload dokumen (PDF, JPG, PNG, maksimal 5 MB,
  divalidasi dari isi file, bukan hanya ekstensi)
- Validasi NISN 10 digit dan tahun lulus
- Status pendaftaran bertahap: draft, submitted, payment expired, paid,
  verified, rejected
- Pembayaran Midtrans dengan webhook dan batas waktu pembayaran
- Akun staf dengan peran dan izin akses per peran
- Dashboard staf, ekspor Excel, dan admin Django
- Background task dengan Celery dan Redis, cache dengan django-redis
- Monitoring error dengan Sentry

## Struktur proyek

```text
apps/
  accounts/      Akun staf, peran, dan izin akses
  registration/  Pendaftaran siswa, dokumen, validasi, dashboard staf
  payments/      Pembayaran Midtrans, webhook, layanan pembayaran
config/
  settings/      base, development, production
templates/       Template HTML
static/          Aset statis
```

## Menjalankan lokal

Butuh Python 3.11 atau lebih baru dan PostgreSQL.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py runserver
```

Isi `.env` sebelum menjalankan: `DJANGO_SECRET_KEY`,
`DJANGO_ALLOWED_HOSTS`, kredensial database (`DB_ENGINE`, `DB_NAME`,
`DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`), dan kredensial Midtrans
(`MIDTRANS_SERVER_KEY`, `MIDTRANS_CLIENT_KEY`, `MIDTRANS_MERCHANT_ID`,
`MIDTRANS_WEBHOOK_SECRET`). Lihat `.env.example` untuk daftar lengkapnya.

Halaman utama mengalihkan ke formulir pendaftaran di
`/registration/create/`. Panel admin ada di `/admin/`.

## Test

```bash
python manage.py test
```

## Deployment

`build.sh` memasang dependensi, mengumpulkan file statis, dan menjalankan
migrasi. Settings production ada di `config/settings/production.py`.

## Lisensi

MIT. Lihat [LICENSE](LICENSE).
