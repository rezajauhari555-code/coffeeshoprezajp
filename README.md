# Coffee Shop - Django + SQLite

Frontend: HTML, CSS, Bootstrap, and Django templates.
Backend: Python and Django.
Database: SQLite in `db.sqlite3`, accessed through the Django ORM.

## Windows setup

Open PowerShell in this folder:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py makemigrations coffee
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/`. The first database migration seeds the menu in
SQLite: Espresso, Americano, Cappuccino, Cafe Latte, Kopi Susu Gula Aren,
Caramel Macchiato, Mocha, Vanilla Latte, Matcha Latte, and Chocolate. Add or
edit menu records later by signing in to `/admin/` with the superuser.
Menu photos are loaded from Unsplash; an internet connection is needed to show
them. The cozy cafe and coffee image references are
[Unsplash coffee shop](https://unsplash.com/s/photos/cozy-coffee-shop) and
[Unsplash coffee latte](https://unsplash.com/s/photos/coffee-latte).
The SQLite database is `db.sqlite3` in this folder.

The site supports Bahasa Indonesia, English (UK), and Spanish (Argentina).
Choose a language from the selector in the navigation bar; the preference is
saved in a cookie. Translation source catalogues (`.po`) and compiled catalogues
(`.mo`) are in `locale/`. After editing a `.po` file, rebuild translations with
`python manage.py compilemessages` (GNU gettext is required).

Payment is a classroom demo: submitting the payment form records a payment in the
local database and does not charge a real card or wallet.

The default secret key and DEBUG setting are for local development only. Configure
`DJANGO_SECRET_KEY`, set `DJANGO_DEBUG=0`, and configure `ALLOWED_HOSTS` before
deployment.
