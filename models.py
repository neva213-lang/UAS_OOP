from sqlalchemy import Column, Integer, String, Float
from .database import Base


class Karyawan(Base):
    """Class OOP sekaligus model tabel karyawan pada database."""
    __tablename__ = "karyawan"

    id = Column(Integer, primary_key=True, index=True)
    nama = Column(String(100), nullable=False)
    jabatan = Column(String(100), nullable=False)
    departemen = Column(String(100), nullable=False)
    email = Column(String(120), unique=True, index=True, nullable=False)
    gaji = Column(Float, nullable=False)

    def __repr__(self):
        return f"Karyawan(id={self.id}, nama='{self.nama}', jabatan='{self.jabatan}')"
