from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jose import JWTError, jwt
from typing import Optional
from . import crud, models, schemas
from .database import get_db
from .utils import verify_password
from dotenv import load_dotenv
import os

load_dotenv()

# CORREÇÃO: O tokenUrl DEVE ser uma string válida para satisfazer o Pydantic/FastAPI,
# evitando o erro de validação. Usamos o caminho real para a rota de login.
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token") 

# A função central de Login
def authenticate_user(db: Session, username: str, password: str):
    user = crud.get_user_by_username(db, username)
    if not user:
        return None
    # Verifica a senha que o usuário forneceu (password) contra o hash do DB (user.senha_hash)
    if not verify_password(password, user.senha_hash):
        return None
    return user

# A função central para rotas PROTEGIDAS
def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> models.Usuario:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    # Importação dentro da função para evitar referência circular no início da execução.
    from .utils import SECRET_KEY, ALGORITHM 
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: Optional[str] = payload.get("sub")
        if username is None:
            raise credentials_exception
        token_data = schemas.TokenData(username=username)
    except JWTError:
        raise credentials_exception
        
    user = crud.get_user_by_username(db, username=token_data.username)
    if user is None:
        raise credentials_exception
    return user