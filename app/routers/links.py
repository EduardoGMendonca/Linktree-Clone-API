from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app import schemas, crud, models
from app.database import get_db
from app.auth import get_current_user

router = APIRouter(tags=["links"])

# ROTA PÚBLICA: GET /public/{username}
# Permite que qualquer pessoa veja a lista de links de um usuário.
@router.get("/public/{username}", response_model=List[schemas.LinkOut])
def public_links(username: str, db: Session = Depends(get_db)):
    # 1. Busca o usuário para garantir que ele existe
    user = crud.get_user_by_username_public(db, username)
    if not user:
        raise HTTPException(status_code=404, detail="user not found")
    # 2. Retorna a lista de links associados a esse usuário
    return crud.get_links_for_user(db, user)

# ROTA PROTEGIDA: POST /links/
@router.post("/links/", response_model=schemas.LinkOut)
def create_link(link_in: schemas.LinkCreate, 
                db: Session = Depends(get_db), 
                current_user: models.Usuario = Depends(get_current_user)):
    """Cria um novo link para o usuário autenticado."""
    return crud.create_link(db, current_user, link_in)

# ROTA PROTEGIDA: GET /links/
@router.get("/links/", response_model=List[schemas.LinkOut])
def list_links(db: Session = Depends(get_db), 
               current_user: models.Usuario = Depends(get_current_user)):
    """Lista todos os links do usuário autenticado."""
    return crud.get_links_for_user(db, current_user)

# ROTA PROTEGIDA: GET /links/{link_id}
@router.get("/links/{link_id}", response_model=schemas.LinkOut)
def get_link(link_id: int, 
             db: Session = Depends(get_db), 
             current_user: models.Usuario = Depends(get_current_user)):
    """Retorna um link específico do usuário autenticado."""
    db_link = crud.get_link(db, link_id, current_user)
    if not db_link:
        raise HTTPException(status_code=404, detail="link not found")
    return db_link

# ROTA PROTEGIDA: PUT /links/{link_id}
@router.put("/links/{link_id}", response_model=schemas.LinkOut)
def update_link(link_id: int, 
                link_in: schemas.LinkUpdate, 
                db: Session = Depends(get_db), 
                current_user: models.Usuario = Depends(get_current_user)):
    """Atualiza um link específico do usuário autenticado."""
    db_link = crud.get_link(db, link_id, current_user)
    if not db_link:
        raise HTTPException(status_code=404, detail="link not found")
    return crud.update_link(db, db_link, link_in)

# ROTA PROTEGIDA: DELETE /links/{link_id}
@router.delete("/links/{link_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_link(link_id: int, 
                db: Session = Depends(get_db), 
                current_user: models.Usuario = Depends(get_current_user)):
    """Deleta um link específico do usuário autenticado."""
    db_link = crud.get_link(db, link_id, current_user)
    if not db_link:
        raise HTTPException(status_code=404, detail="link not found")
    crud.delete_link(db, db_link)
    return