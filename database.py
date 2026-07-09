from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase,sessionmaker

from pathlib import Path


BASE_DIR = Path(__file__).parent
DB_PATH = BASE_DIR / "data"
DB_PATH.mkdir(exist_ok=True)

DATABASE_URL = f"sqlite:///{DB_PATH}/customer_platform.db"

class Base(DeclarativeBase) :
    pass

engine = create_engine(DATABASE_URL,echo=False)
SessionLocal = sessionmaker(bind=engine)

