# Quickstart

```powershell
cd "D:\todolist django"

# sekali saja
py -3.14 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe setup_db.py
.venv\Scripts\python.exe manage.py migrate
.venv\Scripts\python.exe create_superuser.py

# setiap kali mau pakai
.\run.bat
```

Buka http://127.0.0.1:8000/ — admin di http://127.0.0.1:8000/admin/.

Perintah lain:

```powershell
.venv\Scripts\python.exe manage.py test        # 25 tes
.venv\Scripts\python.exe smoke_test.py        # smoke test manual
```

Penjelasan lengkap: [README.md](README.md).
