r"""Buat database MySQL dari file .env (idempotent).

Jalankan: .venv\Scripts\python.exe setup_db.py
"""

import os
import re
import sys
from pathlib import Path

import MySQLdb
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


def main() -> int:
    db_name = os.getenv("DB_NAME", "todolist_db")
    if not re.fullmatch(r"[A-Za-z0-9_]+", db_name):
        print(f"❌ Nama database tidak valid: {db_name!r}")
        return 1

    try:
        conn = MySQLdb.connect(
            host=os.getenv("DB_HOST", "127.0.0.1"),
            user=os.getenv("DB_USER", "root"),
            passwd=os.getenv("DB_PASSWORD", ""),
            port=int(os.getenv("DB_PORT", "3306")),
            charset="utf8mb4",
        )
    except MySQLdb.Error as exc:
        print(f"❌ Gagal terhubung ke MySQL: {exc}")
        return 1

    try:
        with conn.cursor() as cursor:
            cursor.execute(
                f"CREATE DATABASE IF NOT EXISTS `{db_name}` "
                "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
            )
        conn.commit()
    except MySQLdb.Error as exc:
        print(f"❌ Gagal membuat database: {exc}")
        return 1
    finally:
        conn.close()

    print(f"✓ Database '{db_name}' siap.")
    print("✓ Koneksi MySQL berhasil.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
