from sqlalchemy.orm import Session
from . import models, schemas, utils
from typing import List, Optional

# ---------- Usuarios ----------
def get_user_by_username(db: Session, username: str) -> Optional[models.Usuario]:
    return db.query(models.Usuario).filter(models.Usuario.username == username).first()

def get_user_by_email(db: Session, email: str) -> Optional[models.Usuario]:
    return db.query(models.Usuario).filter(models.Usuario.email == email).first()

def create_user(db: Session, user_in: schemas.UsuarioCreate) -> models.Usuario:
    hashed = utils.get_password_hash(user_in.senha)
    db_user = models.Usuario(
        username=user_in.username,
        name=user_in.name,
        email=user_in.email,
        senha_hash=hashed
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# ---------- Links ----------
def create_link(db: Session, user: models.Usuario, link: schemas.LinkCreate) -> models.Link:
    db_link = models.Link(titulo=link.titulo, url=link.url, user_id=user.id)
    db.add(db_link)
    db.commit()
    db.refresh(db_link)
    return db_link

def get_links_for_user(db: Session, user: models.Usuario) -> List[models.Link]:
    return db.query(models.Link).filter(models.Link.user_id == user.id).order_by(models.Link.created_at.desc()).all()

def get_link(db: Session, link_id: int, user: models.Usuario) -> Optional[models.Link]:
    return db.query(models.Link).filter(models.Link.id == link_id, models.Link.user_id == user.id).first()

def update_link(db: Session, db_link: models.Link, link_in: schemas.LinkUpdate) -> models.Link:
    if link_in.titulo is not None:
        db_link.titulo = link_in.titulo
    if link_in.url is not None:
        db_link.url = link_in.url
    db.commit()
    db.refresh(db_link)
    return db_link

def delete_link(db: Session, db_link: models.Link) -> None:
    db.delete(db_link)
    db.commit()

# ---------- Public lookup ----------
def get_user_by_username_public(db: Session, username: str) -> Optional[models.Usuario]:
    return db.query(models.Usuario).filter(models.Usuario.username == username).first()