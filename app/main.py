# app/main.py (CORRIGIDO)
from fastapi import FastAPI
# MUDANÇA CRÍTICA: Adicionar 'OAuth2' à importação de fastapi.security
from fastapi.openapi.models import OAuthFlows, OAuthFlowPassword
from fastapi.security import OAuth2
from app.database import engine, Base
import app.models
from app.routers import users as users_router, links as links_router, auth as auth_router

# 1. Cria as tabelas se não existirem
Base.metadata.create_all(bind=engine)

# 2. Define o esquema de segurança OAuth2 personalizado (para o Swagger)
# Isso permite que o Swagger use o fluxo de password.
oauth2_scheme = OAuth2(
    flows=OAuthFlows(
        password=OAuthFlowPassword(tokenUrl="/auth/token")
    )
)

# 3. Inicializa o FastAPI
app = FastAPI(
    title="Linktree Clone API",
    # Desabilita a resposta 422 da documentação
    responses={422: {"description": "Validation Error (Removed from docs)"}}, 
    # Passamos o esquema de segurança para o OpenAPI (Swagger)
    openapi_extra={
        "security": [{"OAuth2PasswordBearer": []}]
    }
)

# 4. Inclui os Routers
app.include_router(auth_router.router, prefix="/auth")
app.include_router(users_router.router, prefix="/users")
app.include_router(links_router.router)

@app.get("/")
def root():
    return {"message": "Linktree Clone API running"}