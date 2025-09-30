from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os

load_dotenv()

# Usa a variável de ambiente DATABASE_URL. Se não encontrar, usa um SQLite de fallback.
DATABASE_URL = os.getenv("DATABASE_URL") or "sqlite:///./test.db"

# O pool_pre_ping é bom para conexões de longa duração, como em servidores.
engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()