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
