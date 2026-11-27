CATATAN: ini dokumen lama yang disimpan sebagai arsip.
Perintah `py -3.14 ...`, Django 4.2, dan klaim Docker/mysql-connector di dalamnya SUDAH USANG.
Panduan yang berlaku: README.md di akar proyek.

# 📚 Project File Structure & Explanation

## 🏗️ Struktur Lengkap Proyek

```
D:/todolist django/
│
├── 📄 Core Configuration & Setup
│   ├── .env                          # Environment variables (MySQL credentials)
│   ├── .env.example                  # Template .env untuk dipublikasikan
│   ├── manage.py                     # Django management CLI
│   ├── requirements.txt              # Python dependencies
│   └── .gitignore                    # Git ignore rules
│
├── 🐍 Project Settings & URLs
│   └── todolist_config/              # Main Django project folder
│       ├── __init__.py               # Package initializer
│       ├── settings.py               # Django settings (DB config, apps, etc)
│       ├── urls.py                   # Main URL router
│       ├── wsgi.py                   # WSGI application (for servers)
│       └── asgi.py                   # ASGI application (for async)
│
├── 📝 Todo Application
│   └── todos/                        # Main app folder
│       ├── __init__.py               # Package initializer
│       ├── models.py                 # Todo model definition
│       ├── views.py                  # CRUD views (list, create, update, delete)
│       ├── forms.py                  # Django form for Todo
│       ├── urls.py                   # App URL routes
│       ├── admin.py                  # Django Admin customization
│       ├── apps.py                   # App configuration
│       ├── tests.py                  # Unit tests
│       └── migrations/               # Database migrations
│           ├── __init__.py           # Package initializer
│           └── 0001_initial.py       # Initial Todo model migration
│
├── 🎨 Templates (HTML)
│   └── templates/                    # Template folder
│       ├── base.html                 # Base template (Bootstrap, common layout)
│       └── todos/                    # App-specific templates
│           ├── todo_list.html        # Halaman daftar semua todos
│           ├── todo_form.html        # Form create/edit todo
│           └── todo_confirm_delete.html # Konfirmasi hapus todo
│
├── 🧪 Utility Scripts
│   ├── setup_db.py                   # Create MySQL database
│   ├── create_superuser.py           # Create Django superuser
│   └── test_app.py                   # Comprehensive test & verification
│
└── 📖 Documentation
    ├── README.md                     # Detailed documentation
    ├── QUICKSTART.md                 # Quick start guide
    └── PROJECT_STRUCTURE.md          # This file
```

---

## 📄 File-by-File Explanation

### **Core Project Files**

#### `.env`
```env
SECRET_KEY=django-insecure-...
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
DB_ENGINE=django.db.backends.mysql
DB_NAME=todolist_db
DB_USER=root
DB_PASSWORD=root123
DB_HOST=127.0.0.1
DB_PORT=3306
```
**Fungsi:** Menyimpan environment variables untuk konfigurasi aplikasi  
**⚠️ PENTING:** Jangan commit .env ke git!

#### `requirements.txt`
```
Django==4.2
mysqlclient==2.3.2
python-dotenv==1.2.4
mysql-connector-python==26.10.0
```
**Fungsi:** List dependencies Python untuk reproducible environment  
**Install:** `pip install -r requirements.txt`

#### `manage.py`
**Fungsi:** Django management CLI script  
**Usage:** `python manage.py [command]`  
**Commands:**
- `runserver` - Jalankan development server
- `migrate` - Apply database migrations
- `makemigrations` - Create migrations
- `createsuperuser` - Create admin user
- `shell` - Interactive Django shell

---

### **Django Project Configuration** (`todolist_config/`)

#### `settings.py`
**Key Sections:**
- **Imports & BASE_DIR:** Konfigurasi Path
- **SECRET_KEY:** Django secret (from .env)
- **DEBUG:** Development mode (from .env)
- **ALLOWED_HOSTS:** Allowed domain/IP (from .env)
- **INSTALLED_APPS:** Registered Django apps
  - Built-in: admin, auth, contenttypes, sessions, messages, staticfiles
  - Custom: `todos` app
- **TEMPLATES:** Template configuration dengan Bootstrap CDN
- **DATABASES:** MySQL connection settings (from .env)
- **TIME_ZONE:** Set to UTC (customize as needed)

#### `urls.py`
**Function:** Main URL router untuk seluruh aplikasi

```python
urlpatterns = [
    path('admin/', admin.site.urls),      # Django Admin
    path('', include('todos.urls')),      # Include todos app URLs
]
```

#### `wsgi.py` & `asgi.py`
**Function:** Entry points untuk web servers (production deployment)  
- WSGI: Traditional synchronous servers (Gunicorn, uWSGI)
- ASGI: Async servers (Uvicorn, Daphne)

---

### **Todo Application** (`todos/`)

#### `models.py`
**Todo Model fields:**
```
id (BigAutoField)          - Primary key
title (CharField)          - Max 255 chars, required
description (TextField)    - Optional notes
is_completed (BooleanField)- Status (default: False)
created_at (DateTimeField) - Auto timestamp
updated_at (DateTimeField) - Auto timestamp
```

**Meta options:**
- `ordering = ['-created_at']` - Latest first
- `verbose_name = "Todo"` - Singular name
- `verbose_name_plural = "Todos"` - Plural name

#### `views.py`
**Class-based views (CBV):**

1. **TodoListView** (ListView)
   - Display all todos
   - Paginate (10 per page)
   - Include form context

2. **TodoCreateView** (CreateView)
   - Create new todo
   - Redirect to list after save

3. **TodoUpdateView** (UpdateView)
   - Edit existing todo
   - Pre-populate form

4. **TodoDeleteView** (DeleteView)
   - Delete todo with confirmation

**Functions:**
- `toggle_todo()` - Toggle is_completed via POST (AJAX support)
- `todo_api_list()` - JSON API endpoint

#### `forms.py`
**TodoForm (ModelForm)**
- Fields: title, description, is_completed
- Widgets:
  - title: TextInput dengan placeholder
  - description: Textarea (3 rows)
  - is_completed: CheckboxInput
- Bootstrap 5 CSS classes

#### `urls.py`
**URL Patterns:**
```
/                    → todo_list (GET)
/create/             → todo_create (GET/POST)
/<id>/edit/          → todo_update (GET/POST)
/<id>/delete/        → todo_delete (GET/POST)
/<id>/toggle/        → toggle_todo (POST)
/api/list/           → todo_api_list (GET JSON)
```

#### `admin.py`
**TodoAdmin (ModelAdmin)**
- list_display: title, status, created_at, updated_at
- list_filter: is_completed, created_at
- search_fields: title, description
- readonly_fields: created_at, updated_at
- Custom status display with badges

---

### **Templates** (`templates/`)

#### `base.html`
- Bootstrap 5 CSS
- Responsive layout
- Navigation bar
- Style untuk todo items
- JavaScript untuk AJAX toggle

**Key Features:**
- Purple gradient background
- Card-based layout
- Completed todo styling (strikethrough)
- Mobile responsive

#### `todo_list.html` (extends base.html)
**Sections:**
1. **Title & Stats** - Show total todos count
2. **Create Form** - Quick add todo
3. **Todo Items** - List dengan checkbox, edit, delete
4. **Empty State** - Message jika tidak ada todos

#### `todo_form.html` (extends base.html)
**Sections:**
1. **Form Title** - "Buat Todo Baru" atau "Edit Todo"
2. **Error Messages** - Display validation errors
3. **Form Fields**:
   - Title (required)
   - Description (optional)
   - is_completed checkbox
4. **Action Buttons** - Save / Cancel

#### `todo_confirm_delete.html` (extends base.html)
**Sections:**
1. **Warning Alert** - Tindakan tidak dapat dibatalkan
2. **Todo Preview** - Show detail yang akan dihapus
3. **Confirm Buttons** - Hapus Permanen / Batal

---

### **Utility Scripts**

#### `setup_db.py`
```python
# Connect to MySQL (no database)
# CREATE DATABASE IF NOT EXISTS todolist_db
# Set charset to utf8mb4
```
**Output:** Database siap untuk migrations

#### `create_superuser.py`
```python
# Django setup
# Create superuser: admin / admin@example.com / admin123
```
**Purpose:** Setup admin user untuk akses Django Admin

#### `test_app.py`
**Comprehensive testing:**
1. Database connection ✓
2. Admin user verification ✓
3. Create sample todos ✓
4. List all todos ✓
5. Admin registration check ✓
6. Table structure verification ✓
7. JSON serialization test ✓

**Output:** Statistics & sample data

---

## 🚀 Common Django Commands

```bash
# Development server
python manage.py runserver

# Database migrations
python manage.py makemigrations
python manage.py migrate
python manage.py migrate --fake-initial

# Admin
python manage.py createsuperuser
python manage.py changepassword admin

# Database
python manage.py dbshell

# Shell
python manage.py shell
>>> from todos.models import Todo
>>> Todo.objects.all()

# Check
python manage.py check

# Static files (production)
python manage.py collectstatic

# Cleanup
python manage.py cleanup
```

---

## 📊 Database Schema

### Table: `todos_todo`

```
+----------+------------------+------+-----+------------------+
| Field    | Type             | Null | Key | Extra            |
+----------+------------------+------+-----+------------------+
| id       | bigint           | NO   | PRI | auto_increment   |
| title    | varchar(255)     | NO   |     |                  |
| descrip  | longtext         | YES  |     |                  |
| is_compl | tinyint(1)       | NO   |     |                  |
| created  | datetime(6)      | NO   |     |                  |
| updated  | datetime(6)      | NO   |     |                  |
+----------+------------------+------+-----+------------------+
```

---

## 🔄 Data Flow

```
User Request
    ↓
URL Router (urls.py)
    ↓
View (views.py)
    ↓
Model Query (models.py)
    ↓
Database (MySQL)
    ↓
Model Instance
    ↓
Form/Serialization (forms.py)
    ↓
Template Rendering (templates/)
    ↓
HTML Response to Browser
```

---

## 🛡️ Security Checklist

- [ ] Change SECRET_KEY in production
- [ ] Set DEBUG = False
- [ ] Use strong database password
- [ ] Configure ALLOWED_HOSTS
- [ ] Enable HTTPS
- [ ] Use environment variables for secrets
- [ ] Regular backups
- [ ] Update Django security patches

---

## 📚 Learning Path

**Level 1: Basic**
- [ ] Run server: `python manage.py runserver`
- [ ] Access: http://127.0.0.1:8000/
- [ ] Create todos via UI

**Level 2: Intermediate**
- [ ] Explore Django Admin: /admin/
- [ ] Check database: phpMyAdmin
- [ ] Read models.py & views.py
- [ ] Test API: /api/list/

**Level 3: Advanced**
- [ ] Modify models & create migrations
- [ ] Add custom views/forms
- [ ] Extend templates
- [ ] Write tests
- [ ] Deploy to production

---

**Happy Learning! 🎉**
