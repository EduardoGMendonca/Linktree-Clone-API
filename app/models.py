from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime, timezone

from .database import Base

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(128), unique=True, index=True, nullable=False) 
    name = Column(String(256), nullable=False)
    email = Column(String(256), unique=True, index=True, nullable=False)
    # CORREÇÃO: String(256) para garantir que o hash da senha caiba (resolve o 500)
    senha_hash = Column(String(256), nullable=False)
    # CORREÇÃO: Usando lambda e timezone.utc para evitar o warning utcnow
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    links = relationship("Link", back_populates="dono", cascade="all, delete-orphan")


class Link(Base):
    __tablename__ = "links"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(256), nullable=False)
    url = Column(String(1024), nullable=False)
    # CORREÇÃO: Usando lambda e timezone.utc
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    user_id = Column(Integer, ForeignKey("usuarios.id", ondelete="CASCADE"), nullable=False)

    dono = relationship("Usuario", back_populates="links")