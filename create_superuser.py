r"""Buat admin user dari .env, tanpa gagal kalau sudah ada.

Jalankan: .venv\Scripts\python.exe create_superuser.py
Bisa juga pakai: .venv\Scripts\python.exe manage.py createsuperuser
"""

import os
import sys
from pathlib import Path

import django
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "todolist_config.settings")
django.setup()

from django.contrib.auth import get_user_model  # noqa: E402

User = get_user_model()


def main() -> int:
    username = os.getenv("ADMIN_USERNAME", "admin")
    email = os.getenv("ADMIN_EMAIL", "admin@example.com")
    password = os.getenv("ADMIN_PASSWORD", "admin123")

    if User.objects.filter(username=username).exists():
        print(f"→ Superuser '{username}' sudah ada, tidak ada perubahan.")
        return 0

    User.objects.create_superuser(username, email, password)
    print(f"✓ Superuser '{username}' dibuat.")
    if password == "admin123":
        print("⚠️ Password masih default. Ganti sebelum dipakai di luar laptop ini:")
        print(f"   .venv\\Scripts\\python.exe manage.py changepassword {username}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
