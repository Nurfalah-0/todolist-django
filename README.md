# catat. — To-Do List Django

Aplikasi to-do list sederhana dengan Django + MySQL. Antarmuka satu halaman:
tambah tugas, tandai selesai tanpa reload, filter aktif/selesai, cari, edit,
hapus, dan progres keseluruhan.

## Stack

| Komponen | Versi |
|---|---|
| Python | 3.14 (`py -3.14`) |
| Django | 6.1.3 |
| Database | MySQL 8.4 (Laragon), database `todolist_db` |
| Driver | mysqlclient 2.3.2 |
| Env | python-dotenv 1.2.4 |

Semua dependensi terpasang di virtualenv proyek (`.venv/`), bukan di Python
global. Ini penting: Django 4.2 yang terpasang global **tidak kompatibel**
dengan Python 3.14 (crash saat test client menyalin template context).

## Mulai cepat

```powershell
cd "D:\todolist django"

# 1. Virtualenv (sekali saja)
py -3.14 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt

# 2. Konfigurasi (sekali saja; .env sudah ada di mesin ini)
Copy-Item .env.example .env

# 3. Jalankan
.\run.bat
```

Buka <http://127.0.0.1:8000/>. Admin: <http://127.0.0.1:8000/admin/>.

`run.bat` (atau `.\run.ps1`) selalu memakai `.venv\Scripts\python.exe`, jadi
versi Django yang benar selalu terpakai. Argumen tambahan diteruskan, misalnya
`.\run.bat 0.0.0.0:8000`.

### Alternatif: aktifkan virtualenv

```powershell
.venv\Scripts\activate
python manage.py runserver 127.0.0.1:8000
```

Setelah aktivasi, `python` menunjuk ke venv. Tanpa aktivasi, `python` di PATH
menunjuk ke Python bawaan Laragon yang **tidak** punya Django.

## Perintah harian

Semua perintah dijalankan dari `D:\todolist django` dengan venv:

```powershell
# tes otomatis (25 tes: model, view, filter, search, pagination, toggle, API, admin)
.venv\Scripts\python.exe manage.py test

# cek konfigurasi
.venv\Scripts\python.exe manage.py check

# migrasi
.venv\Scripts\python.exe manage.py makemigrations
.venv\Scripts\python.exe manage.py migrate

# superuser dari .env (idempotent, aman dijalankan berulang)
.venv\Scripts\python.exe create_superuser.py

# buat database kalau belum ada
.venv\Scripts\python.exe setup_db.py

# smoke test manual: koneksi DB, tabel, admin, JSON (menulis 4 contoh tugas ke DB)
.venv\Scripts\python.exe smoke_test.py
```

## Konfigurasi `.env`

```ini
SECRET_KEY=...            # sudah digenerate; jangan di-commit
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

DB_ENGINE=django.db.backends.mysql
DB_NAME=todolist_db
DB_USER=root
DB_PASSWORD=...
DB_HOST=127.0.0.1
DB_PORT=3306

ADMIN_USERNAME=admin
ADMIN_EMAIL=admin@example.com
ADMIN_PASSWORD=...
```

`.env` diabaikan git (lihat `.gitignore`); `.env.example` adalah templatnya.
DB_ENGINE bisa diganti ke `django.db.backends.sqlite3` (dengan `DB_NAME=db.sqlite3`)
kalau tidak ingin memakai MySQL.

## Endpoint

| URL | Fungsi |
|---|---|
| `/` | Daftar tugas (`?status=active\|done`, `?q=kata`, `?page=N`) |
| `/create/` | Form tambah tugas |
| `/<id>/edit/` | Form edit |
| `/<id>/delete/` | Konfirmasi hapus |
| `/<id>/toggle/` | POST: balik status; AJAX (X-Requested-With) mengembalikan JSON statistik |
| `/api/list/` | JSON semua tugas |
| `/admin/` | Django admin |

## Struktur

```
todolist_config/     settings, urls, wsgi, asgi
todos/               models, views, forms, admin, urls, tests
  static/todos/      app.css, app.js
  migrations/        0001_initial
templates/           base.html, todos/*.html
manage.py            entry point (tanpa shebang, lihat catatan di dalamnya)
run.bat / run.ps1    launcher server
smoke_test.py        smoke test manual
setup_db.py          buat database dari .env
create_superuser.py  buat admin dari .env
docs/legacy/         catatan lama (versi & perintahnya sudah usang)
```

## Catatan Windows

- **Jangan menambahkan shebang ke `manage.py`.** Launcher `py` menghormati
  `#!/usr/bin/env python`, sehingga `py manage.py` memakai `python` pertama di
  PATH (Python 3.12 embed bawaan Laragon, tanpa Django). Tanpa shebang,
  `py manage.py` memakai Python 3.14 default.
- **Console Windows memakai cp1252.** Skrip yang mencetak emoji akan crash
  (`UnicodeEncodeError`); `smoke_test.py` sengaja hanya memakai ASCII.
- `run.bat` bekerja tanpa mengubah Execution Policy; `run.ps1` mungkin perlu
  `Set-ExecutionPolicy -Scope Process Bypass`.

## Sebelum dipakai di luar lokal

- Set `DEBUG=False` dan isi `ALLOWED_HOSTS` dengan domain asli.
- Ganti `SECRET_KEY` dan password admin; jangan pakai `admin123`.
- Jalankan `manage.py collectstatic` (hasilnya ke `staticfiles/`).
- Pakai WSGI/ASGI server (misalnya waitress/gunicorn), bukan `runserver`.
