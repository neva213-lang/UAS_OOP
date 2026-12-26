from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "sqlite:///./karyawan.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}  # Khusus SQLite
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    """Menyediakan session database untuk setiap request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
