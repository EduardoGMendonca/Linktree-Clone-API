# app/routers/users.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app import schemas, crud
from app.database import get_db

router = APIRouter(tags=["users"])

@router.post("/", response_model=schemas.UsuarioOut, status_code=status.HTTP_201_CREATED)
def criar_usuario(usuario: schemas.UsuarioCreate, db: Session = Depends(get_db)):
    if crud.get_user_by_username(db, usuario.username):
        raise HTTPException(status_code=400, detail="username already registered")
    if crud.get_user_by_email(db, usuario.email):
        raise HTTPException(status_code=400, detail="email already registered")
    user = crud.create_user(db, usuario)
    return user