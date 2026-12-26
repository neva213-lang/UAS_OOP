from fastapi import FastAPI
from .database import Base, engine
from .routers import router

# Membuat tabel secara otomatis ketika aplikasi dijalankan.
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="REST API Manajemen Data Karyawan",
    description="Contoh penerapan OOP dan CRUD menggunakan Python, FastAPI, dan SQLite.",
    version="1.0.0"
)

app.include_router(router)


@app.get("/", tags=["Beranda"])
def beranda():
    return {
        "message": "REST API Manajemen Data Karyawan aktif.",
        "dokumentasi": "/docs",
        "endpoint_karyawan": "/api/karyawan/"
    }
