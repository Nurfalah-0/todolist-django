r"""Smoke test manual untuk Todo List Django.

Bukan file tes otomatis: jalankan dengan `.venv\Scripts\python.exe smoke_test.py`.
Tes otomatisnya ada di todos/tests.py, jalankan dengan
`.venv\Scripts\python.exe manage.py test`.

Output sengaja memakai karakter ASCII saja supaya aman di console Windows
(cp1252), yang tidak bisa mencetak emoji.
"""

import os
import sys

import django
from dotenv import load_dotenv

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'todolist_config.settings')
django.setup()

from django.contrib.auth.models import User  # noqa: E402
from django.db import connection, connections  # noqa: E402

from todos.models import Todo  # noqa: E402

print("=" * 60)
print("[test] TESTING DJANGO TODO LIST APPLICATION")
print("=" * 60)

# 1. Test Database Connection
print("\n[1] Testing Database Connection...")
try:
    db_conn = connections['default']
    with db_conn.cursor() as cursor:
        cursor.execute("SELECT VERSION();")
        version = cursor.fetchone()
    print(f"[ok] Database connection OK: {version[0]}")
except Exception as exc:  # noqa: BLE001
    print(f"[fail] Database connection failed: {exc}")
    sys.exit(1)

# 2. Check User
print("\n[2] Checking Admin User...")
try:
    admin = User.objects.get(username='admin')
    print(f"[ok] Admin user exists: {admin.email}")
except User.DoesNotExist:
    print("[warn] Admin user not found")

# 3. Create Sample Todos
print("\n[3] Creating Sample Todo Items...")
try:
    sample_todos = [
        {
            'title': 'Beli groceries di Hypermart',
            'description': 'Beli telur, susu, roti, dan sayuran',
            'is_completed': False,
        },
        {
            'title': 'Selesaikan dokumentasi Django',
            'description': 'Tulis README dan QUICKSTART guide',
            'is_completed': True,
        },
        {
            'title': 'Setup Docker MySQL WSL2',
            'description': 'Pastikan port 3306 terekspos ke host',
            'is_completed': True,
        },
        {
            'title': 'Test aplikasi di browser',
            'description': None,
            'is_completed': False,
        },
    ]

    created_count = 0
    for todo_data in sample_todos:
        todo, created = Todo.objects.get_or_create(
            title=todo_data['title'],
            defaults={
                'description': todo_data['description'],
                'is_completed': todo_data['is_completed'],
            },
        )
        if created:
            created_count += 1
            print(f"  [created] {todo.title}")
        else:
            print(f"  [exists]  {todo.title}")

    print(f"\n[ok] Total todos created in this session: {created_count}")

except Exception as exc:  # noqa: BLE001
    print(f"[fail] Error creating todos: {exc}")
    sys.exit(1)

# 4. Display All Todos
print("\n[4] Listing All Todos in Database...")
try:
    todos = Todo.objects.all()
    total = todos.count()
    completed = todos.filter(is_completed=True).count()
    pending = todos.filter(is_completed=False).count()

    print("\nStatistics:")
    print(f"  - Total: {total}")
    print(f"  - Completed: {completed}")
    print(f"  - Pending: {pending}")

    print("\nTodo List:")
    for todo in todos:
        status = "[x]" if todo.is_completed else "[ ]"
        print(f"  {status} [{todo.id}] {todo.title}")
        if todo.description:
            print(f"        {todo.description}")

except Exception as exc:  # noqa: BLE001
    print(f"[fail] Error listing todos: {exc}")
    sys.exit(1)

# 5. Test Django Admin
print("\n[5] Checking Django Admin...")
try:
    from django.contrib.admin.sites import site

    registered_models = [model.__name__ for model in site._registry.keys()]
    if 'Todo' in registered_models:
        print("[ok] Todo model registered in Django Admin")
    else:
        print("[warn] Todo model NOT in admin registry")
        print(f"  Registered models: {registered_models}")
except Exception as exc:  # noqa: BLE001
    print(f"[warn] Admin check failed: {exc}")

# 6. Verify Table Structure
print("\n[6] Verifying Database Table Structure...")
try:
    with connection.cursor() as cursor:
        cursor.execute("DESCRIBE todos_todo;")
        columns = cursor.fetchall()

    print("\n  Table: todos_todo")
    print("  Columns:")
    for col in columns:
        col_name = col[0]
        col_type = col[1]
        nullable = "NULL" if col[2] == "YES" else "NOT NULL"
        print(f"    - {col_name:20} {col_type:20} {nullable}")

except Exception as exc:  # noqa: BLE001
    print(f"[warn] Could not describe table (non-MySQL engine?): {exc}")

# 7. API Test
print("\n[7] Testing JSON Serialization...")
try:
    import json

    todos_data = list(
        Todo.objects.all().values(
            'id', 'title', 'description', 'is_completed', 'created_at', 'updated_at'
        )
    )
    json.dumps(todos_data, indent=2, default=str)
    print("[ok] JSON serialization works")
    print("  Sample JSON (first 2 todos):")
    print(json.dumps(todos_data[:2], indent=4, default=str))

except Exception as exc:  # noqa: BLE001
    print(f"[fail] Error serializing JSON: {exc}")

# Summary
print("\n" + "=" * 60)
print("[ok] TESTING COMPLETED SUCCESSFULLY")
print("=" * 60)

print("\nNext steps:")
print("  1. Run: run.bat            (atau: .venv\\Scripts\\python.exe manage.py runserver)")
print("  2. Open browser: http://127.0.0.1:8000/")
print("  3. Admin panel: http://127.0.0.1:8000/admin/")
print("  4. API JSON: http://127.0.0.1:8000/api/list/")
print("  5. Check phpMyAdmin: https://pma.localhost")

print("\n" + "=" * 60)
