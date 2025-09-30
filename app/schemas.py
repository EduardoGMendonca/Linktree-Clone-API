from pydantic import BaseModel, EmailStr, constr
from typing import Optional, List
from datetime import datetime

# ========== Usuario ==========
class UsuarioBase(BaseModel):
    username: constr(strip_whitespace=True, min_length=3, max_length=128)
    name: constr(strip_whitespace=True, min_length=1, max_length=256) 
    email: EmailStr

class UsuarioCreate(UsuarioBase):
    senha: constr(min_length=6)

class UsuarioOut(UsuarioBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True

# ========== Link ==========
class LinkBase(BaseModel):
    titulo: constr(strip_whitespace=True, min_length=1, max_length=256)
    url: constr(strip_whitespace=True, min_length=5, max_length=1024)

class LinkCreate(LinkBase):
    pass

class LinkUpdate(BaseModel):
    titulo: Optional[str]
    url: Optional[str]

class LinkOut(LinkBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True

# ========== Token ==========
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None