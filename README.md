# Coffee Shop — Django

Aplikasi web Coffee Shop berbahasa Indonesia dengan Django, Bootstrap, dan SQLite.

## Teknologi

- Python dan Django 5.2+
- Django template dengan HTML, CSS, dan Bootstrap
- SQLite (`db.sqlite3`)
- Mendukung Bahasa Indonesia, English (UK), dan Español (Argentina)

## Persyaratan

- Python 3.10 atau lebih baru
- `pip`
- Koneksi internet untuk memuat foto menu dari Unsplash

## Menjalankan aplikasi

### 1. Masuk ke folder proyek

```bash
cd coffeeshoprezajp
```

### 2. Buat dan aktifkan virtual environment

**Linux/macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell):**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Instal dependency

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Siapkan database

Migrasi akan membuat tabel SQLite dan mengisi menu awal.

```bash
python manage.py migrate
```

### 5. Jalankan server

```bash
python manage.py runserver
```

Buka aplikasi di <http://127.0.0.1:8000/>.

Tekan `Ctrl+C` untuk menghentikan server.

## Deploy ke Render

Repository ini menyertakan `render.yaml` untuk membuat web service di Render:

1. Push repository ke GitHub.
2. Di [Render Dashboard](https://dashboard.render.com/), pilih **New +** lalu
   **Blueprint**.
3. Hubungkan akun GitHub, pilih repository ini, lalu buat Blueprint.
4. Render akan memasang dependency, menyiapkan static files dan database, lalu
   menjalankan web service. URL publik muncul di dashboard setelah deploy selesai.

Blueprint membuat service gratis dengan SQLite lokal. Penyimpanan filesystem pada
service gratis bersifat sementara; database dan data pengguna/pesanan bisa hilang
saat service dibuat ulang atau di-deploy ulang. Gunakan database PostgreSQL
persistent sebelum menyimpan data penting. Pembayaran aplikasi ini hanya simulasi,
bukan untuk transaksi nyata.

## Deploy ke PythonAnywhere

1. Buat akun di [PythonAnywhere](https://www.pythonanywhere.com/), lalu buka tab
   **Consoles** dan mulai console Bash.
2. Clone repository dan instal dependency. Python 3.10+ diperlukan oleh Django
   5.2; gunakan versi Python yang sama saat membuat virtualenv dan web app.

   ```bash
   git clone https://github.com/rezajauhari555-code/coffeeshoprezajp.git
   cd coffeeshoprezajp
   mkvirtualenv --python=/usr/bin/python3.10 coffeeshop-venv
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py collectstatic --no-input
   ```

3. Pada tab **Web**, pilih **Add a new web app**, domain akun, lalu **Manual
   configuration** dan versi Python yang sama dengan virtualenv.
4. Di bagian **Virtualenv**, isi
   `/home/YOUR_USERNAME/.virtualenvs/coffeeshop-venv`.
5. Dari tab **Web**, buka file WSGI yang ditautkan pada bagian **Code**. Ganti
   isinya dengan konfigurasi berikut. Ganti `YOUR_USERNAME` dan nilai secret
   key. Buat secret key dengan `python -c "import secrets; print(secrets.token_urlsafe(50))"`
   di console. File WSGI ini berada di akun hosting, jangan commit secret key
   ke repository.

   ```python
   import os
   import sys

   project_path = "/home/YOUR_USERNAME/coffeeshoprezajp"
   if project_path not in sys.path:
       sys.path.insert(0, project_path)

   os.environ["DJANGO_SETTINGS_MODULE"] = "coffee_shop.settings"
   os.environ["DJANGO_SECRET_KEY"] = "GANTI_DENGAN_SECRET_KEY"
   os.environ["DJANGO_DEBUG"] = "0"
   os.environ["ALLOWED_HOSTS"] = "YOUR_USERNAME.pythonanywhere.com"

   from django.core.wsgi import get_wsgi_application

   application = get_wsgi_application()
   ```

6. Klik **Reload** pada tab **Web**. Buka `https://YOUR_USERNAME.pythonanywhere.com/`.

Static files disajikan oleh WhiteNoise setelah perintah `collectstatic`. Database
SQLite berada di folder proyek pada akun PythonAnywhere; jangan hapus folder itu
saat memperbarui kode agar database tetap ada. Untuk memperbarui aplikasi, jalankan
`git pull` di folder proyek, lalu ulangi `migrate` dan `collectstatic`, dan tekan
**Reload** pada tab **Web**.

## Halaman penting

| Halaman | Alamat |
| --- | --- |
| Beranda/menu | <http://127.0.0.1:8000/> |
| Login | <http://127.0.0.1:8000/login/> |
| Registrasi | <http://127.0.0.1:8000/register/> |
| Admin Django | <http://127.0.0.1:8000/admin/> |
| Dashboard chef | <http://127.0.0.1:8000/chef/> |
| Dashboard pramusaji | <http://127.0.0.1:8000/pramusaji/> |

## Membuat akun admin

Untuk mengelola menu melalui halaman admin:

```bash
python manage.py createsuperuser
```

Isi username, email, dan password sesuai perintah. Setelah itu buka
<http://127.0.0.1:8000/admin/>.

## Menjalankan test

```bash
python manage.py test
```

## Konfigurasi environment

Pengaturan berikut opsional untuk pengembangan lokal:

```bash
export DJANGO_SECRET_KEY="ubah-dengan-kunci-rahasia"
export DJANGO_DEBUG=1
```

Untuk PowerShell:

```powershell
$env:DJANGO_SECRET_KEY="ubah-dengan-kunci-rahasia"
$env:DJANGO_DEBUG="1"
```

Nilai default secret key dan `DEBUG=True` hanya untuk pengembangan lokal. Sebelum
deploy di luar Render, gunakan secret key yang aman, set `DJANGO_DEBUG=0`, dan
atur `ALLOWED_HOSTS` sebagai environment variable, misalnya:

```bash
export ALLOWED_HOSTS="contoh.com,www.contoh.com"
```

## Catatan

- Database aplikasi tersimpan di `db.sqlite3` dalam folder proyek.
- Menu awal dimuat melalui migrasi `coffee/migrations/0002_seed_menu.py`.
- Pembayaran pada aplikasi adalah simulasi/demo kelas: data pembayaran disimpan
  secara lokal dan tidak melakukan penarikan uang atau pembayaran kartu/wallet nyata.
- Untuk memperbarui katalog terjemahan setelah mengubah file `.po`, jalankan
  `python manage.py compilemessages`. GNU gettext harus tersedia di sistem.
