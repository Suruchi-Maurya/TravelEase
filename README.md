# 🌍 YatraYug — Travel Agency Web Application

A full-stack travel agency web application built with **Django 5.2** and **Bootstrap 5**. The platform allows visitors to explore travel destinations and packages, make booking inquiries, contact the agency, and register/login as users. Administrators can manage travel packages and view contact/registration/booking data through a protected dashboard.

---

## 📋 Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Architecture](#-project-architecture)
- [Folder Structure](#-folder-structure)
- [Database Models](#-database-models)
- [URL Routes](#-url-routes)
- [Page Overview](#-page-overview)
- [Getting Started](#-getting-started)
- [Configuration](#-configuration)
- [Running the Application](#-running-the-application)
- [Admin Panel](#-admin-panel)

---

## ✨ Features

| Feature | Description |
|---|---|
| 🏠 **Home Page** | Hero banner with animated destination cycling, packages showcase, services, gallery, and about section |
| 📦 **Travel Packages** | Dynamically loaded packages from the database (admin-uploaded) |
| 📅 **Booking Form** | Fully functional booking form — data saved to database |
| 🛎️ **Services** | Highlights core offerings: hotels, food, safety guide, global travel, fastest travel, adventures |
| 🖼️ **Gallery** | Image grid showcasing popular destinations |
| 📖 **About** | Agency description and information page |
| 📬 **Contact** | Contact form that saves inquiries to the database |
| 👤 **User Registration** | Sign-up with server-side validation and duplicate email detection |
| 🔐 **User Login** | Session-based login with hashed password verification |
| 🔓 **Logout** | Securely clears the session on logout |
| 📊 **Admin Dashboard** | Protected dashboard showing contact submissions, registered users, booking inquiries, and a package upload form |
| ⚙️ **Django Admin** | Full CRUD access to all models via Django's built-in admin interface |

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Backend** | Python 3.x, Django 5.2 |
| **Database** | SQLite3 (development) |
| **Frontend** | HTML5, CSS3, Bootstrap 5.3 |
| **Icons** | Font Awesome 7.0 |
| **Fonts** | Google Fonts (Poppins) |
| **Secrets Management** | python-decouple (`.env` file) |
| **Password Hashing** | Django's `make_password` / `check_password` |
| **Static Files** | Django Static Files system |
| **Media Files** | Django Media Files system |
| **Session Management** | Django Sessions |

---

## 🏗️ Project Architecture

This project follows Django's standard **MVT (Model–View–Template)** architecture:

```
Browser Request
      │
      ▼
┌─────────────────────────────────┐
│         URL Dispatcher          │  ← myproject/urls.py
│   Maps URL patterns to views    │
└────────────────┬────────────────┘
                 │
                 ▼
┌─────────────────────────────────┐
│            Views Layer          │  ← myapp/views.py
│  Business logic, DB queries,    │
│  validation, session handling   │
└──────┬──────────────────┬───────┘
       │                  │
       ▼                  ▼
┌──────────────┐   ┌──────────────────┐
│  Models Layer│   │  Template Layer  │  ← templates/*.html
│  (ORM / DB)  │   │  HTML rendering  │
│ myapp/models │   │  with Django TTL │
└──────────────┘   └──────────────────┘
       │
       ▼
┌──────────────┐
│   SQLite3    │  ← db.sqlite3
│   Database   │
└──────────────┘
```

### Key Architectural Decisions

- **Single Django App (`myapp`)** — All models, views, and business logic live in one app, suitable for a small-to-medium project scope.
- **Global Templates Directory** — Templates are stored at the project root level (`templates/`) rather than inside `myapp/templates/`, configured via `settings.py`.
- **Session-based Authentication** — Custom login/logout using Django sessions with hashed password storage.
- **Environment Variables** — Secrets are loaded from a `.env` file via `python-decouple`. The `.env` file is git-ignored so secrets never enter version control.
- **Media Upload Support** — Package images are uploaded at runtime via the admin dashboard and served through Django's media URL in DEBUG mode.

---

## 📁 Folder Structure

```
travel aggency/                     ← Project root
│
├── manage.py                       ← Django CLI management script
├── db.sqlite3                      ← SQLite database file (git-ignored)
├── requirements.txt                ← Python dependencies (django, python-decouple)
├── .env                            ← Secret environment variables (git-ignored)
├── .env.example                    ← Template for .env — safe to commit
├── .gitignore                      ← Ignores .env, __pycache__, media/, db, etc.
├── README.md                       ← This file
│
├── myproject/                      ← Django project configuration package
│   ├── __init__.py
│   ├── settings.py                 ← Settings: secrets from .env, MEDIA_ROOT, installed apps
│   ├── urls.py                     ← Root URL routing (all 17 URL patterns defined here)
│   ├── asgi.py                     ← ASGI entry point (for async servers)
│   └── wsgi.py                     ← WSGI entry point (for traditional servers)
│
├── myapp/                          ← Main Django application package
│   ├── __init__.py
│   ├── admin.py                    ← Registers Contact, Signup, Package, Booking in Django Admin
│   ├── apps.py                     ← App configuration (name: myapp)
│   ├── models.py                   ← Database models (Contact, Signup, Package, Booking)
│   ├── views.py                    ← All view functions (page renders + validated form handlers)
│   ├── tests.py                    ← Placeholder for unit tests
│   │
│   ├── migrations/                 ← Database migration history
│   │   ├── 0001_initial.py         ← Creates Contact model
│   │   ├── 0002_signup.py          ← Adds Signup model
│   │   ├── 0003_package.py         ← Adds Package model
│   │   └── 0004_booking_alter_...  ← Adds Booking model; mobile→CharField; password→128 chars
│   │
│   └── static/                     ← App static files (served by Django)
│       ├── style.css               ← Main stylesheet for all public pages
│       └── image/                  ← All static image assets (50+ destination images)
│
└── templates/                      ← HTML templates (project-level, globally accessible)
    ├── index.html                  ← Home page (hero, packages loop, services, gallery, about)
    ├── about.html                  ← Dedicated About page
    ├── book.html                   ← Dedicated Booking page (DB-backed form with CSRF)
    ├── contact.html                ← Contact form page
    ├── gallery.html                ← Gallery page
    ├── package.html                ← Packages listing page
    ├── services.html               ← Services page
    ├── signup.html                 ← User registration page (validates & hashes password)
    ├── login.html                  ← User login page
    └── dashboard.html              ← Admin dashboard (session-gated, logout button included)
```

---

## 🗃️ Database Models

All models are defined in [`myapp/models.py`](myapp/models.py).

### `Contact`
Stores messages submitted through the Contact Us form.

| Field | Type | Description |
|---|---|---|
| `name` | `CharField(100)` | Visitor's name |
| `email` | `EmailField(254)` | Visitor's email address |
| `mobile` | `CharField(15)` | Visitor's mobile number (preserves leading zeros / country codes) |
| `message` | `TextField` | Message body |

### `Signup`
Stores registered user credentials.

| Field | Type | Description |
|---|---|---|
| `name` | `CharField(100)` | User's full name |
| `email` | `EmailField(254)` | User's email (unique — duplicate registrations rejected) |
| `mobile` | `CharField(15)` | User's mobile number |
| `password` | `CharField(128)` | **Django-hashed password** (PBKDF2/SHA256 — never plain text) |

### `Package`
Stores travel packages uploaded by the admin via the dashboard.

| Field | Type | Description |
|---|---|---|
| `image` | `FileField` | Package image (uploaded to `media/`) |
| `name` | `CharField(100)` | Package/destination name |
| `details` | `CharField(500)` | Short description |
| `price` | `IntegerField` | Price in Indian Rupees (₹) |

### `Booking`
Stores trip booking inquiries submitted through the Booking form.

| Field | Type | Description |
|---|---|---|
| `name` | `CharField(100)` | Traveller's name |
| `email` | `EmailField(254)` | Traveller's email |
| `destination` | `CharField(200)` | Requested destination |
| `people` | `CharField(10)` | Number of travellers |
| `arrival` | `DateField` | Arrival date |
| `leaving` | `DateField` | Departure date |
| `notes` | `TextField` | Optional special requests |
| `created_at` | `DateTimeField` | Auto-set on creation |

---

## 🔗 URL Routes

All URL patterns are defined in [`myproject/urls.py`](myproject/urls.py).

| URL Pattern | View Function | Description |
|---|---|---|
| `/` | `views.index` | Home page |
| `/about/` | `views.about` | About page |
| `/book/` | `views.book` | Booking page |
| `/bookingcode/` | `views.bookingcode` | Booking form submission handler (POST) |
| `/package/` | `views.package` | Packages listing |
| `/gallery/` | `views.gallery` | Gallery page |
| `/services/` | `views.services` | Services page |
| `/contact/` | `views.contact` | Contact form |
| `/contactcode/` | `views.contactcode` | Contact form submission handler (POST) |
| `/signup/` | `views.signup` | Registration form |
| `/signupcode/` | `views.signupcode` | Registration handler (POST) |
| `/loginn/` | `views.loginn` | Login form |
| `/logincode/` | `views.logincode` | Login handler (POST) |
| `/logout/` | `views.logout` | Clears session and redirects to login |
| `/dashboard/` | `views.dashboard` | Admin dashboard (session-protected) |
| `/addpackage/` | `views.addpackage` | Package upload handler (POST, from dashboard) |
| `/admin/` | Django Admin | Django built-in admin panel |
| `/media/<path>` | Static media server | Served only when `DEBUG=True` |

---

## 📄 Page Overview

### Home Page (`/`)
The main landing page includes:
- **Navbar** — fixed top navigation with links to all sections and Sign Up / Login
- **Hero Section** — full-width banner with animated CSS text cycling through world destinations (France, Spain, USA, China, India, etc.)
- **Book Section** — inline booking form that saves to the `Booking` model in the database
- **Packages Section** — dynamically rendered cards from the `Package` database model
- **Services Section** — six service cards: Affordable Hotel, Food & Drinks, Safety Guide, Around The World, Fastest Travel, Adventures
- **Gallery Section** — image grid of Rajasthan, Spain, Jaipur, England, etc.
- **About Section** — agency description with a "Read More" button
- **Footer** — agency name, social media icons, copyright

### Dashboard (`/dashboard/`)
Session-protected admin page that shows:
1. **Contact Submissions** — table of all Contact form entries
2. **Registered Users** — table of all users (password column hidden for security)
3. **Booking Inquiries** — table of all booking submissions sorted by newest first
4. **Add Package** — form to upload new travel packages (image, name, description, price)
5. **Logout button** — top-right, clears session

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd "travel aggency"
```

### 2. Create a Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

```bash
# Copy the example file
copy .env.example .env   # Windows
# cp .env.example .env   # macOS/Linux

# Edit .env and set a strong SECRET_KEY for production
```

> **Generate a strong secret key:**
> ```bash
> python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
> ```

### 5. Apply Migrations

```bash
python manage.py migrate
```

### 6. Create a Django Superuser (for Admin Panel)

```bash
python manage.py createsuperuser
```

---

## ⚙️ Configuration

Key settings in [`myproject/settings.py`](myproject/settings.py) — all sensitive values read from `.env`:

| Setting | `.env` Key | Default | Notes |
|---|---|---|---|
| `SECRET_KEY` | `SECRET_KEY` | — | **Required.** Generate a unique key per deployment |
| `DEBUG` | `DEBUG` | `False` | Set `True` only in development |
| `ALLOWED_HOSTS` | `ALLOWED_HOSTS` | `127.0.0.1,localhost` | Comma-separated list of allowed hosts |
| `MEDIA_ROOT` | — | `BASE_DIR / 'media'` | Where uploaded files are stored |
| `MEDIA_URL` | — | `/media/` | URL prefix for uploaded files |

---

## ▶️ Running the Application

```bash
python manage.py runserver
```

Open your browser and navigate to:

- 🌐 **Website:** [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- 📅 **Book a Trip:** [http://127.0.0.1:8000/book/](http://127.0.0.1:8000/book/)
- 🔧 **Admin Panel:** [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)
- 📊 **Dashboard:** [http://127.0.0.1:8000/dashboard/](http://127.0.0.1:8000/dashboard/) *(requires login first)*

---

## 🔧 Admin Panel

The Django Admin panel is available at `/admin/`. All four models are registered:

- **Contact** — view and manage contact form submissions
- **Signup** — view and manage registered users
- **Package** — view, add, edit, and delete travel packages
- **Booking** — view and manage booking inquiries

To access the admin panel, create a superuser:
```bash
python manage.py createsuperuser
```

---

## 🔒 Security Features

| Feature | Implementation |
|---|---|
| **Hashed Passwords** | `make_password()` on signup; `check_password()` on login (PBKDF2/SHA256) |
| **CSRF Protection** | All POST forms include `{% csrf_token %}` |
| **Secret Key in Env** | Loaded from `.env` via `python-decouple` — never hardcoded |
| **Session Auth** | Login creates a session; Logout flushes it completely |
| **Duplicate Email Guard** | Signup rejects if email already registered |
| **Server-side Validation** | All form handlers validate required fields before DB write |
| **Dashboard Protection** | Session check on every dashboard/addpackage request |
| **`.gitignore`** | `.env` and `db.sqlite3` are excluded from version control |

---

## 🚀 Future Improvements

- [ ] Migrate from SQLite to PostgreSQL for production
- [ ] Use Django's built-in `auth` system for richer user management
- [ ] Add email confirmation for signups
- [ ] Add search functionality (search bar is currently UI-only)
- [ ] Make the booking status trackable (pending / confirmed / cancelled)
- [ ] Add unit and integration tests in `tests.py`

---

## 👩‍💻 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Copy `.env.example` → `.env` and fill in your values
4. Commit your changes: `git commit -m "Add your feature"`
5. Push to the branch: `git push origin feature/your-feature`
6. Open a Pull Request

---

## 📄 License

This project is for educational purposes. Feel free to use and modify it.

---

*Built with ❤️ using Django & Bootstrap*
