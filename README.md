# REST API Manajemen Data Karyawan

Proyek tugas Python berbasis **Object-Oriented Programming (OOP)** yang menerapkan operasi **CRUD (Create, Read, Update, Delete)** melalui REST API.

## 1. Studi kasus
Aplikasi digunakan untuk mengelola data karyawan sebuah perusahaan. Data yang disimpan meliputi nama, jabatan, departemen, email, dan gaji.

## 2. Teknologi
- Python 3.10 atau lebih baru
- FastAPI sebagai framework REST API
- SQLAlchemy sebagai ORM untuk mengakses database
- SQLite sebagai database
- Pydantic untuk validasi data

## 3. Struktur folder
```text
CRUD_REST_API_Karyawan/
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   ├── routers.py
│   ├── schemas.py
│   └── services.py
├── .gitignore
├── requirements.txt
└── README.md
```

## 4. Cara menjalankan di Windows
Pastikan Python sudah terpasang. Buka CMD/Terminal pada folder proyek, lalu jalankan:

```bash
python -m venv venv
venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Jika berhasil, buka:
- Halaman API: http://127.0.0.1:8000/
- Dokumentasi interaktif Swagger: http://127.0.0.1:8000/docs

Database `karyawan.db` akan dibuat otomatis di folder proyek saat aplikasi pertama kali dijalankan.

## 5. Daftar endpoint CRUD

| Method | Endpoint | Fungsi |
|---|---|---|
| POST | `/api/karyawan/` | Menambahkan data karyawan |
| GET | `/api/karyawan/` | Menampilkan semua karyawan |
| GET | `/api/karyawan/{id}` | Menampilkan detail karyawan |
| PUT | `/api/karyawan/{id}` | Mengubah data karyawan |
| DELETE | `/api/karyawan/{id}` | Menghapus data karyawan |

## 6. Contoh pengujian melalui Swagger
Buka `http://127.0.0.1:8000/docs`, pilih endpoint, lalu klik **Try it out**.

Contoh JSON untuk POST:
```json
{
  "nama": "Andi Saputra",
  "jabatan": "Staff Administrasi",
  "departemen": "Operasional",
  "email": "andi@example.com",
  "gaji": 4500000
}
```

Untuk PUT, gunakan format JSON yang sama dan masukkan ID karyawan pada URL.

## 7. Penjelasan penerapan OOP
- **Class `Karyawan`** pada `models.py` merupakan cetak biru objek dan representasi tabel karyawan.
- **Class `KaryawanService`** pada `services.py` mengelompokkan proses bisnis CRUD ke dalam method.
- **Object** dibuat ketika data baru disimpan melalui `Karyawan(**data.model_dump())`.
- **Encapsulation/pengelompokan tanggung jawab** diterapkan dengan memisahkan model, service, skema validasi, database, dan router ke file berbeda.
- Method `create`, `get_all`, `get_by_id`, `update`, dan `delete` menjalankan operasi CRUD.

## 8. Alur kerja aplikasi
1. Pengguna mengirim request HTTP melalui Swagger atau aplikasi klien.
2. Router menerima request dan memvalidasi input menggunakan Pydantic.
3. Router memanggil method pada `KaryawanService`.
4. Service berinteraksi dengan database SQLite melalui SQLAlchemy.
5. API mengirimkan response dalam format JSON dengan status HTTP yang sesuai.

## 9. Catatan
- Email harus unik. Jika email sudah dipakai, API mengembalikan status `409`.
- Jika ID tidak ditemukan, API mengembalikan status `404`.
- Data wajib divalidasi; gaji harus lebih besar dari nol.
- Ini merupakan proyek pembelajaran lokal, belum dilengkapi autentikasi dan otorisasi untuk penggunaan produksi.
