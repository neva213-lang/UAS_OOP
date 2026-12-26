from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .database import get_db
from .schemas import KaryawanCreate, KaryawanUpdate, KaryawanResponse
from .services import KaryawanService

router = APIRouter(prefix="/api/karyawan", tags=["Karyawan"])


@router.post("/", response_model=KaryawanResponse, status_code=status.HTTP_201_CREATED)
def tambah_karyawan(data: KaryawanCreate, db: Session = Depends(get_db)):
    try:
        return KaryawanService.create(db, data)
    except ValueError as error:
        raise HTTPException(status_code=409, detail=str(error))


@router.get("/", response_model=list[KaryawanResponse])
def daftar_karyawan(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return KaryawanService.get_all(db, skip, limit)


@router.get("/{karyawan_id}", response_model=KaryawanResponse)
def detail_karyawan(karyawan_id: int, db: Session = Depends(get_db)):
    karyawan = KaryawanService.get_by_id(db, karyawan_id)
    if not karyawan:
        raise HTTPException(status_code=404, detail="Data karyawan tidak ditemukan.")
    return karyawan


@router.put("/{karyawan_id}", response_model=KaryawanResponse)
def ubah_karyawan(karyawan_id: int, data: KaryawanUpdate, db: Session = Depends(get_db)):
    try:
        karyawan = KaryawanService.update(db, karyawan_id, data)
    except ValueError as error:
        raise HTTPException(status_code=409, detail=str(error))
    if not karyawan:
        raise HTTPException(status_code=404, detail="Data karyawan tidak ditemukan.")
    return karyawan


@router.delete("/{karyawan_id}")
def hapus_karyawan(karyawan_id: int, db: Session = Depends(get_db)):
    berhasil = KaryawanService.delete(db, karyawan_id)
    if not berhasil:
        raise HTTPException(status_code=404, detail="Data karyawan tidak ditemukan.")
    return {"message": "Data karyawan berhasil dihapus."}
