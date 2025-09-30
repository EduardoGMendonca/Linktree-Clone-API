# Linktree Clone API

API RESTful desenvolvida com **FastAPI**, replicando as principais funcionalidades de plataformas como Linktree.  
Permite o registro de usuários, autenticação via **JWT** e gerenciamento completo (**CRUD**) de links associados a um perfil público.

---

## Tecnologias Utilizadas

| Tecnologia | Descrição |
| :--- | :--- |
| **Python** | Linguagem principal do projeto. |
| **FastAPI** | Framework de alto desempenho para construção da API. |
| **Pydantic** | Validação e definição de schemas de dados. |
| **SQLAlchemy** | ORM para comunicação com o banco de dados. |
| **PostgreSQL** | Banco de dados relacional. |
| **JWT (PyJWT & python-jose)** | Autenticação segura via JSON Web Tokens. |
| **Uvicorn** | Servidor ASGI rápido e leve. |
| **Dotenv** | Gerenciamento de variáveis de ambiente. |

---

## Estrutura de Pastas

```bash
lintree-clone/
│
├── app/
│   ├── routers/         # Rotas organizadas por contexto (auth, users, links)
│   │   ├── auth.py
│   │   ├── links.py
│   │   └── users.py
│   │
│   ├── auth.py          # Funções auxiliares de autenticação e JWT
│   ├── crud.py          # Operações de banco de dados (Create, Read, Update, Delete)
│   ├── database.py      # Configuração e conexão com o banco de dados
│   ├── main.py          # Ponto de entrada da aplicação FastAPI
│   ├── models.py        # Definições das tabelas do banco (SQLAlchemy)
│   ├── schemas.py       # Validações e schemas (Pydantic)
│   └── utils.py         # Funções utilitárias
│
├── requirements.txt     # Dependências do projeto
├── .env.example         # Exemplo de variáveis de ambiente
└── README.md            # Documentação do projeto
```

---

## Configuração e Instalação

### Pré-requisitos
- Python 3.8+
- `pip` (gerenciador de pacotes do Python)
- PostgreSQL instalado e configurado

### 1. Clonar o Repositório
```bash
git clone https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git
cd SEU_REPOSITORIO
```

### 2. Criar e Ativar o Ambiente Virtual
```bash
# Criar ambiente virtual
python -m venv .venv

# Ativar (Linux/macOS)
source .venv/bin/activate

# Ativar (Windows PowerShell)
.venv\Scripts\Activate.ps1
```

### 3. Instalar Dependências
```bash
pip install -r requirements.txt
```

### 4. Configurar Variáveis de Ambiente
Crie um arquivo **`.env`** na raiz do projeto:

```ini
SECRET_KEY="SUA_CHAVE_SECRETA_MUITO_LONGA_E_RANDOMICA_AQUI"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=30
DATABASE_URL="postgresql://usuario:senha@localhost:5432/nome_do_banco"
```

> Ajuste `DATABASE_URL` conforme a sua configuração local do PostgreSQL.

### 5. Rodar a Aplicação
```bash
uvicorn app.main:app --reload
```

---

## Documentação e Testes

- Swagger UI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)  
- ReDoc: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

### Fluxo de Teste
1. Criar usuário: `POST /users/`
2. Login: `POST /auth/token`
3. Autorizar no Swagger
4. Testar CRUD de links: `/links/`

---

## Endpoints Principais

### Usuários e Autenticação
| Método | Rota | Descrição |
| :--- | :--- | :--- |
| `POST` | `/users/` | Cria um novo usuário. |
| `POST` | `/auth/token` | Faz login e retorna um **JWT**. |

### Gerenciamento de Links (Protegido)
Requer autenticação via Bearer Token.

| Método | Rota | Descrição |
| :--- | :--- | :--- |
| `POST` | `/links/` | Cria um novo link. |
| `GET` | `/links/` | Lista todos os links do usuário autenticado. |
| `PUT` | `/links/{link_id}` | Atualiza o link com o ID informado. |
| `DELETE` | `/links/{link_id}` | Remove o link com o ID informado. |

### Perfil Público
| Método | Rota | Descrição |
| :--- | :--- | :--- |
| `GET` | `/public/{username}` | Retorna todos os links públicos de um usuário. |

---

## Melhorias Futuras
- Deploy em serviços como Railway, Render ou Heroku.  
- Integração com banco de dados em nuvem.  
- Suporte à ordenação e customização de links.  
- Testes automatizados com **Pytest**.