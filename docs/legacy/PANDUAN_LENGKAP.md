CATATAN: ini dokumen lama yang disimpan sebagai arsip.
Perintah `py -3.14 ...`, Django 4.2, dan klaim Docker/mysql-connector di dalamnya SUDAH USANG.
Panduan yang berlaku: README.md di akar proyek.

# 🎯 Panduan Lengkap Django Todo List - Dari A sampai Z

Dokumentasi lengkap untuk developer baru yang ingin memahami aplikasi Todo List ini.

---

## 📖 Daftar Isi

1. [Pengenalan](#pengenalan)
2. [Prasyarat](#prasyarat)
3. [Setup Awal (First Time)](#setup-awal)
4. [Menjalankan Aplikasi](#menjalankan-aplikasi)
5. [Menggunakan Aplikasi](#menggunakan-aplikasi)
6. [Operasi Database](#operasi-database)
7. [Development & Customization](#development--customization)
8. [Troubleshooting](#troubleshooting)

---

## 📚 Pengenalan

Ini adalah aplikasi **To-Do List** yang dibangun dengan:
- **Framework:** Django 4.2 (Python web framework)
- **Database:** MySQL 8.0 (di Docker WSL2)
- **Frontend:** HTML5 + Bootstrap 5 + Vanilla JavaScript
- **API:** REST JSON endpoints

### Fitur:
- ✅ CRUD todos (Buat, Baca, Update, Hapus)
- ✅ Toggle status (selesai/belum)
- ✅ UI responsif dengan Bootstrap 5
- ✅ Django Admin interface
- ✅ JSON API endpoints
- ✅ AJAX toggle tanpa reload

---

## ⚙️ Prasyarat

### Install (HANYA SEKALI)

**Lingkungan:**
- Windows 10/11 dengan WSL2
- Docker running dengan MySQL 8.0 container
- Python 3.14 (atau 3.11+)

**Verifikasi instalasi:**

```bash
# Cek Python
py -3.14 --version
# Output: Python 3.14.x

# Cek MySQL di WSL2
mysql -h 127.0.0.1 -u root -proot123 -e "SELECT VERSION();"
# Output: 8.0.46

# Cek Docker
docker ps | grep mysql
# Output: MySQL container harus running
```

---

## 🚀 Setup Awal (First Time)

### Step 1: Clone/Extract Proyek

```bash
# Navigasi ke folder
cd "D:/todolist django"

# Verifikasi struktur
ls -la
# Expected: manage.py, .env, todos/, templates/, todolist_config/
```

### Step 2: Install Dependencies

```bash
# Install semua requirements
py -3.14 -m pip install -r requirements.txt

# Verifikasi
py -3.14 -m django --version
# Output: 4.2
```

### Step 3: Setup Database

```bash
# Buat database MySQL
py -3.14 setup_db.py

# Output:
# ✓ Database 'todolist_db' siap.
# ✓ Koneksi MySQL berhasil.
```

### Step 4: Migrate Database

```bash
# Buat tabel dari models
py -3.14 manage.py migrate

# Output:
# Applying contenttypes.0001_initial... OK
# Applying auth.0001_initial... OK
# ...
# Applying todos.0001_initial... OK
```

### Step 5: Buat Admin User

```bash
# Buat superuser
py -3.14 create_superuser.py

# Output:
# ✓ Superuser 'admin' berhasil dibuat
```

### Step 6: Test Aplikasi

```bash
# Jalankan test lengkap
py -3.14 test_app.py

# Output:
# ✅ TESTING COMPLETED SUCCESSFULLY!
# 📊 Statistics: Total: X, Completed: Y, Pending: Z
```

**✅ SELESAI! Setup sudah rapi.**

---

## ▶️ Menjalankan Aplikasi

### Setiap Kali Ingin Pakai

```bash
# Terminal 1: Jalankan server Django
cd "D:/todolist django"
py -3.14 manage.py runserver 127.0.0.1:8000

# Output:
# Django version 4.2, using settings 'todolist_config.settings'
# Starting development server at http://127.0.0.1:8000/
# Quit the server with CTRL-BREAK.
```

```bash
# Terminal 2: Buka browser (biarkan server tetap running di terminal 1)
# Atau buka manual di browser
```

### Akses Aplikasi

| Link | Deskripsi | Login |
|------|-----------|-------|
| http://127.0.0.1:8000/ | 📝 Halaman utama todo list | - |
| http://127.0.0.1:8000/admin/ | 🔧 Django Admin Panel | admin / admin123 |
| http://127.0.0.1:8000/api/list/ | 📡 JSON API semua todos | - |

### Hentikan Server

```bash
# Di terminal tempat server running, tekan:
CTRL + BREAK    (atau CTRL + C)

# Atau force stop:
# Cari PID: netstat -ano | findstr 8000
# Kill: taskkill /PID [PID] /F
```

---

## 💻 Menggunakan Aplikasi

### Via Web Interface

#### 1. **Halaman Utama** (`http://127.0.0.1:8000/`)

```
📝 Todo List
┌─────────────────────────────────┐
│ Buat Todo Baru                  │
│ [Input field] [Tambah button]   │
└─────────────────────────────────┘

Daftar Tugas
┌─────────────────────────────────┐
│ ☐ Beli groceries               │
│   └─ Beli di supermarket        │
│   [✏️ Edit] [🗑️ Hapus]          │
├─────────────────────────────────┤
│ ☑ Setup Docker MySQL           │
│   └─ Pastikan port 3306 OK      │
│   [✏️ Edit] [🗑️ Hapus]          │
└─────────────────────────────────┘
```

**Actions:**
- **Checkbox:** Klik untuk toggle status (selesai ↔ belum)
- **Edit (✏️):** Buka form untuk edit
- **Hapus (🗑️):** Buka konfirmasi delete
- **Input + Tambah:** Buat todo baru

#### 2. **Membuat Todo Baru**

```
1. Ketik judul di field "Masukkan judul tugas..."
2. Klik tombol "Tambah"
3. Atau klik "Buat Todo Baru" untuk form detail
```

**Form Detail** (`/create/`):
- Judul: Required
- Catatan: Optional
- Selesai: Optional checkbox
- Klik "💾 Simpan"

#### 3. **Edit Todo**

```
1. Klik tombol Edit (✏️)
2. Form terbuka dengan data lama
3. Ubah yang perlu
4. Klik "💾 Simpan" atau "❌ Batal"
```

#### 4. **Hapus Todo**

```
1. Klik tombol Hapus (🗑️)
2. Halaman konfirmasi muncul
3. Review detail todo
4. Klik "🗑️ Hapus Permanen" atau "❌ Batal"
```

**⚠️ Tidak bisa dibatalkan! Hati-hati.**

#### 5. **Toggle Status**

```
Sebelum:  ☐ Beli groceries (belum selesai)
Klik checkbox...
Sesudah:  ☑ Beli groceries (selesai - strikethrough)
```

**Otomatis via AJAX (tanpa reload page):**
```javascript
// Di backend:
GET /<id>/toggle/ → is_completed berubah
```

---

### Via Django Admin

#### Akses Admin Panel

```
1. Buka http://127.0.0.1:8000/admin/
2. Login: admin / admin123
3. Klik "Todos" di menu
```

#### Admin Features

- **List Todos:**
  - Filter: is_completed, created_at
  - Search: title, description
  - Bulk actions

- **Edit Todo:**
  - Edit langsung di interface
  - Validation otomatis
  - Timestamps readonly

- **Add Todo:**
  - Form serupa seperti web interface
  - Inline editing

---

### Via JSON API

#### Endpoint: `GET /api/list/`

```bash
curl http://127.0.0.1:8000/api/list/ | jq

# Output:
{
  "status": "success",
  "data": [
    {
      "id": 1,
      "title": "Beli groceries",
      "description": "Supermarket",
      "is_completed": false,
      "created_at": "2026-11-20T09:00:00Z",
      "updated_at": "2026-11-20T09:00:00Z"
    },
    ...
  ]
}
```

**Use Cases:**
- Frontend React/Vue
- Mobile app
- Third-party integrations

---

## 🗄️ Operasi Database

### Via Django ORM (Python)

```bash
# Masuk Django shell
py -3.14 manage.py shell

# Lihat semua todos
>>> from todos.models import Todo
>>> todos = Todo.objects.all()
>>> for t in todos: print(f"{t.title} - {'✓' if t.is_completed else '○'}")

# Buat todo baru
>>> Todo.objects.create(
...   title="Test task",
...   description="From shell",
...   is_completed=False
... )

# Update todo
>>> todo = Todo.objects.get(id=1)
>>> todo.is_completed = True
>>> todo.save()

# Delete todo
>>> todo = Todo.objects.get(id=2)
>>> todo.delete()

# Filter todos
>>> completed = Todo.objects.filter(is_completed=True)
>>> pending = Todo.objects.filter(is_completed=False)

# Count
>>> Todo.objects.count()
4

# Exit shell
>>> exit()
```

### Via phpMyAdmin

```
1. Buka https://pma.localhost
2. Login: root / root123
3. Database: todolist_db
4. Tabel: todos_todo
5. View data & edit langsung
```

**SQL Commands:**

```sql
-- Lihat semua todos
SELECT * FROM todos_todo;

-- Lihat todos selesai
SELECT * FROM todos_todo WHERE is_completed = 1;

-- Hitung total
SELECT COUNT(*) FROM todos_todo;

-- Update langsung
UPDATE todos_todo SET is_completed = 1 WHERE id = 3;

-- Delete
DELETE FROM todos_todo WHERE id = 5;
```

### Via MySQL Client

```bash
# Connect
mysql -h 127.0.0.1 -u root -proot123 todolist_db

# Query
mysql> SELECT id, title, is_completed FROM todos_todo;
mysql> SELECT COUNT(*) as total FROM todos_todo;

# Exit
mysql> exit
```

---

## 🛠️ Development & Customization

### Mengubah Model

```python
# 1. Edit todos/models.py
class Todo(models.Model):
    priority = models.CharField(max_length=10, default='medium')  # TAMBAH FIELD
    
# 2. Create migration
py -3.14 manage.py makemigrations

# 3. Apply migration
py -3.14 manage.py migrate

# 4. Update form di todos/forms.py
# 5. Update views jika perlu
# 6. Update templates
```

### Menambah View Baru

```python
# todos/views.py

from django.views.generic import TemplateView

class TodoStatistics(TemplateView):
    template_name = 'todos/statistics.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        todos = Todo.objects.all()
        context['total'] = todos.count()
        context['completed'] = todos.filter(is_completed=True).count()
        return context

# todos/urls.py
path('stats/', views.TodoStatistics.as_view(), name='statistics')
```

### Menambah Custom Admin

```python
# todos/admin.py

@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    list_display = ('title', 'status_icon', 'created_at')
    
    def status_icon(self, obj):
        return '✓' if obj.is_completed else '○'
    status_icon.short_description = 'Status'
```

### Testing

```bash
# Jalankan tests
py -3.14 manage.py test

# Test specific app
py -3.14 manage.py test todos

# Dengan verbosity
py -3.14 manage.py test todos -v 2
```

---

## 🐛 Troubleshooting

### Problem 1: "Unknown database 'todolist_db'"

```bash
# Solution:
py -3.14 setup_db.py

# Verifikasi:
mysql -h 127.0.0.1 -u root -proot123 -e "SHOW DATABASES;" | grep todolist
```

### Problem 2: "ModuleNotFoundError: No module named 'django'"

```bash
# ❌ SALAH:
python manage.py runserver

# ✅ BENAR:
py -3.14 manage.py runserver

# Atau:
C:\Users\ORBITELLA\AppData\Local\Programs\Python\Python314\python manage.py runserver
```

### Problem 3: "Can't connect to MySQL server"

**Checklist:**
```
☐ Docker running? → docker ps
☐ MySQL container up? → docker ps | grep mysql
☐ Port 3306 exposed? → netstat -an | grep 3306
☐ Credentials correct? → mysql -h 127.0.0.1 -u root -proot123
☐ Database exists? → mysql -u root -proot123 -e "SHOW DATABASES;"
```

### Problem 4: "CSRF token missing"

```html
<!-- Pastikan form punya csrf_token -->
<form method="post">
    {% csrf_token %}  <!-- HARUS ADA -->
    ...
</form>
```

### Problem 5: Port 8000 sudah dipakai

```bash
# Gunakan port lain:
py -3.14 manage.py runserver 127.0.0.1:8001

# Atau cari & kill process:
netstat -ano | findstr :8000
taskkill /PID [PID] /F
```

### Problem 6: Static files tidak muncul

```bash
# Development (sudah otomatis):
# Django serve static files

# Production:
py -3.14 manage.py collectstatic

# Setup di settings.py:
# STATIC_URL = '/static/'
# STATIC_ROOT = 'staticfiles/'
```

### Problem 7: Todos tidak tampil

```bash
# Cek database punya data?
py -3.14 manage.py shell
>>> from todos.models import Todo
>>> Todo.objects.all().count()

# Cek API:
curl http://127.0.0.1:8000/api/list/

# Cek view:
# browser console (F12) → Network tab
```

### Problem 8: ".env file not found"

```bash
# Copy template:
copy .env.example .env

# Edit dengan credentials:
# DB_USER=root
# DB_PASSWORD=root123
```

---

## 📞 Support & Next Steps

### Dokumentasi Lebih Lanjut

- `README.md` - Dokumentasi lengkap fitur
- `QUICKSTART.md` - Quick start guide
- `PROJECT_STRUCTURE.md` - Penjelasan file struktur

### Links Berguna

- [Django Docs](https://docs.djangoproject.com/)
- [Django Tutorial](https://docs.djangoproject.com/en/4.2/intro/)
- [MySQL Guide](https://dev.mysql.com/doc/)

### Improvement Ideas

- [ ] Add user authentication (login/logout)
- [ ] Add todo categories
- [ ] Add due dates & reminders
- [ ] Add priority levels
- [ ] Add sharing & collaboration
- [ ] Mobile app dengan React Native
- [ ] Deploy ke cloud (Heroku/AWS)

---

## 🎓 Learning Path

```
Week 1: Understand & Use
├── Read QUICKSTART.md
├── Run aplikasi
├── Create/edit/delete todos via UI
└── Explore Django Admin

Week 2: Database & Backend
├── Read README.md & PROJECT_STRUCTURE.md
├── Learn Django models
├── Test via Django shell
├── Check MySQL data di phpMyAdmin
└── Test API endpoints

Week 3: Customize
├── Modify models & create migrations
├── Add custom views
├── Update templates
├── Write tests
└── Deploy locally

Week 4: Deploy
├── Setup production server
├── Use Gunicorn/uWSGI
├── Configure Nginx
├── Enable HTTPS
└── Deploy ke cloud
```

---

**Semoga bermanfaat! Happy coding! 🚀**
