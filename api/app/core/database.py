from sqlalchemy import create_engine
from sqlalchemy.orm import DeclrativeBase, sessionmaker

from app.core.config import settings

engine = create_engine(settings.database_url)
SessionLocal = sessionmaker(bind=engine)

class Base(DeclrativeBase):
    pass

def get_db():
    with SessionLocal() as db:
        yield db