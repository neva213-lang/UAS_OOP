from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from .models import Karyawan
from .schemas import KaryawanCreate, KaryawanUpdate


class KaryawanService:
    """Class service yang menangani proses CRUD karyawan."""

    @staticmethod
    def get_all(db: Session, skip: int = 0, limit: int = 100):
        return db.query(Karyawan).offset(skip).limit(limit).all()

    @staticmethod
    def get_by_id(db: Session, karyawan_id: int):
        return db.query(Karyawan).filter(Karyawan.id == karyawan_id).first()

    @staticmethod
    def create(db: Session, data: KaryawanCreate):
        karyawan = Karyawan(**data.model_dump())
        db.add(karyawan)
        try:
            db.commit()
            db.refresh(karyawan)
            return karyawan
        except IntegrityError:
            db.rollback()
            raise ValueError("Email sudah digunakan oleh karyawan lain.")

    @staticmethod
    def update(db: Session, karyawan_id: int, data: KaryawanUpdate):
        karyawan = KaryawanService.get_by_id(db, karyawan_id)
        if not karyawan:
            return None

        for field, value in data.model_dump().items():
            setattr(karyawan, field, value)

        try:
            db.commit()
            db.refresh(karyawan)
            return karyawan
        except IntegrityError:
            db.rollback()
            raise ValueError("Email sudah digunakan oleh karyawan lain.")

    @staticmethod
    def delete(db: Session, karyawan_id: int):
        karyawan = KaryawanService.get_by_id(db, karyawan_id)
        if not karyawan:
            return False
        db.delete(karyawan)
        db.commit()
        return True
