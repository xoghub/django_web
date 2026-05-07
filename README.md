# Local Library - Django Project

## Deskripsi Aplikasi
Aplikasi **Local Library** adalah sistem manajemen perpustakaan berbasis web yang dirancang untuk membantu pengelola perpustakaan melacak koleksi buku, data penulis, genre, serta status peminjaman buku (tersedia, dipinjam, dalam pemeliharaan, atau dipesan). Proyek ini merupakan hasil dari tutorial Mozilla Developer Network (MDN) Django.

## Technology Stack
- **Bahasa Pemrograman**: Python
- **Framework**: Django 4.2.27
- **Database**: SQLite3 (Default)
- **Frontend**: Django Template System (HTML & CSS)

## Library yang Digunakan
- **Django**: Framework web utama untuk Python.
- **UUID**: Digunakan untuk menghasilkan ID unik (UUID4) pada setiap fisik buku (`BookInstance`).
- **Pathlib**: Digunakan untuk manajemen path file sistem secara modern.

## Arsitektur
Proyek ini menggunakan arsitektur **MVT (Model-View-Template)** yang merupakan pola desain standar Django:
- **Model**: Menangani struktur data dan hubungan antar entitas melalui Django ORM.
- **View**: Menangani logika bisnis, memproses permintaan HTTP, dan mengambil data dari Model.
- **Template**: Mengatur presentasi antarmuka pengguna (User Interface) menggunakan sintaks template Django.

## Struktur File & Folder
Berikut adalah struktur utama proyek ini:
```text
django_web/
├── mytestsite/             # Root direktori proyek Django
│   ├── catalog/            # Aplikasi utama "Local Library"
│   │   ├── admin.py        # Konfigurasi dashboard admin
│   │   ├── apps.py         # Konfigurasi aplikasi catalog
│   │   ├── models.py       # Definisi schema database (ORM)
│   │   ├── tests.py        # Script untuk unit testing
│   │   ├── urls.py         # Routing endpoint aplikasi catalog
│   │   ├── views.py        # Logika tampilan/endpoint (Logic layer)
│   │   ├── templates/      # File HTML untuk tampilan
│   │   └── static/         # Aset statis (CSS, JavaScript, Gambar)
│   ├── mytestsite/         # Folder konfigurasi proyek global
│   │   ├── settings.py     # Konfigurasi global (Database, App, Middleware)
│   │   ├── urls.py         # Root routing (Entry point URL)
│   │   └── wsgi.py/asgi.py # Entry point untuk server web
│   ├── manage.py           # Utilitas CLI Django
│   └── db.sqlite3          # File database SQLite
├── .gitignore              # Daftar file yang diabaikan oleh Git
└── README.md               # Dokumentasi proyek ini
```

## Penamaan File
- `models.py`: Berisi definisi tabel database dalam bentuk class Python.
- `views.py`: Berisi fungsi atau class yang mengolah logika sebelum data ditampilkan ke pengguna.
- `urls.py`: Berisi pemetaan antara path URL dengan fungsi di `views.py`.
- `admin.py`: Digunakan untuk mendaftarkan model agar muncul di dashboard `/admin/`.

## Endpoint yang Tersedia
Aplikasi ini menyediakan beberapa endpoint utama:

| Method | Endpoint | Nama Route | Deskripsi |
|---|---|---|---|
| GET | `/` | (Redirect) | Mengarahkan otomatis ke halaman `/catalog/` |
| GET | `/catalog/` | `index` | Halaman beranda dengan ringkasan statistik koleksi |
| GET | `/catalog/books/` | `books` | Menampilkan daftar semua buku |
| GET | `/catalog/books/<int:pk>` | `book-detail` | Menampilkan detail informasi satu buku tertentu |
| GET | `/catalog/authors/` | `authors` | Menampilkan daftar semua penulis |
| GET | `/catalog/authors/<int:pk>` | `author-detail` | Menampilkan detail informasi satu penulis tertentu |
| GET/POST | `/admin/` | `admin` | Dashboard administrasi untuk manajemen data |

## Schema Database
Database terdiri dari beberapa model yang saling berelasi:
1. **Genre**: Menyimpan kategori buku (contoh: Science Fiction, History).
2. **Language**: Menyimpan bahasa buku (contoh: English, Indonesian).
3. **Author**: Menyimpan data penulis (Nama depan, nama belakang, tanggal lahir, dan tanggal wafat).
4. **Book**: Menyimpan informasi umum buku (Judul, Penulis [Foreign Key], Ringkasan, ISBN, dan Genre [Many-to-Many]).
5. **BookInstance**: Menyimpan salinan fisik buku (ID [UUID], Buku [Foreign Key], Imprint, Tanggal kembali, dan Status peminjaman).

## Cara Setup Project
Ikuti langkah-langkah berikut untuk menyiapkan proyek di lingkungan lokal Anda:

1. **Clone Repository**:
   ```bash
   git clone <repository_url>
   cd django_web
   ```

2. **Buat & Aktifkan Virtual Environment**:
   ```bash
   python -m venv venv
   # Untuk Windows:
   venv\Scripts\activate
   # Untuk Linux/Mac:
   source venv/bin/activate
   ```

3. **Install Django**:
   ```bash
   pip install django
   ```

4. **Jalankan Migrasi Database**:
   Masuk ke folder proyek dan jalankan migrasi untuk membuat tabel:
   ```bash
   cd mytestsite
   python manage.py migrate
   ```

5. **Buat Akun Superuser (Admin)**:
   Gunakan perintah ini untuk membuat akun akses ke `/admin/`:
   ```bash
   python manage.py createsuperuser
   ```

## Cara Run Aplikasi
Setelah setup selesai, jalankan server pengembangan:
```bash
python manage.py runserver
```
Buka browser dan akses `http://127.0.0.1:8000/`.

## Cara Test Aplikasi
Untuk menjalankan unit test yang ada di dalam aplikasi `catalog`, gunakan perintah:
```bash
python manage.py test
```
