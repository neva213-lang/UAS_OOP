from pydantic import BaseModel, EmailStr, Field, ConfigDict


class KaryawanBase(BaseModel):
    nama: str = Field(min_length=2, max_length=100)
    jabatan: str = Field(min_length=2, max_length=100)
    departemen: str = Field(min_length=2, max_length=100)
    email: EmailStr
    gaji: float = Field(gt=0)


class KaryawanCreate(KaryawanBase):
    """Data yang wajib dikirim ketika menambahkan karyawan."""
    pass


class KaryawanUpdate(KaryawanBase):
    """Data yang dikirim ketika memperbarui karyawan."""
    pass


class KaryawanResponse(KaryawanBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
