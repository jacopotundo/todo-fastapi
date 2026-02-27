# Todo FastAPI Service

[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](https://github.com/yourusername/todo-fastapi)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.131+-green.svg)](https://fastapi.tiangolo.com)
[![Python](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Microservizio REST API per la gestione di todo list, sviluppato con **FastAPI** e **SQLAlchemy**. Progettato per lavorare in combinazione con un microservizio Spring Boot per l'autenticazione utenti.

---

## 📋 Indice

- [Panoramica](#-panoramica)
- [Architettura](#-architettura)
- [Tecnologie](#-tecnologie)
- [Struttura del Progetto](#-struttura-del-progetto)
- [Quick Start](#-quick-start)
- [API Endpoints](#-api-endpoints)
- [Autenticazione](#-autenticazione)
- [Integrazione Spring Boot](#-integrazione-spring-boot)
- [Documentazione](#-documentazione)
- [Testing](#-testing)
- [Deployment](#-deployment)
- [Troubleshooting](#-troubleshooting)

---

## 🎯 Panoramica

Todo FastAPI Service è un microservizio che gestisce operazioni CRUD su todo list, con le seguenti caratteristiche:

- ✅ **RESTful API** con FastAPI
- ✅ **Database PostgreSQL** con SQLAlchemy ORM
- ✅ **Autenticazione JWT** compatibile con Spring Boot
- ✅ **Architettura a strati** (Controller → Service → Repository)
- ✅ **Documentazione automatica** con Sphinx
- ✅ **Type safety** con Pydantic
- ✅ **Multi-tenancy logico** tramite owner_email

---

## 🏗️ Architettura

### Panoramica

```
┌─────────────────────────────────────────────────────────────┐
│  Spring Boot (Porta 8080)          FastAPI (Porta 8000)     │
│  ├── Autenticazione utenti         ├── CRUD Todo            │
│  ├── Genera JWT                    ├── Verifica JWT         │
│  └── Database: users, roles        └── Database: todos      │
│                                                             │
│  Collegamento: Token JWT condiviso                          │
└─────────────────────────────────────────────────────────────┘
```

### Layer Architetturali

```
┌─────────────────────────────────────────────────────────────┐
│  Router Layer (Controllers)                                 │
│  └── app/routers/v1/endpoints/                              │
│      ├── todo_router.py          # @RestController          │
│      └── health_router.py                                   │
└─────────────────────────────────────────────────────────────┘
                            ↓ Depends()
┌─────────────────────────────────────────────────────────────┐
│  Service Layer (Business Logic)                             │
│  └── app/services/                                          │
│      └── todo_service.py         # @Service                 │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│  Repository Layer (Data Access)                             │
│  └── app/repositories/                                      │
│      └── todo_repository.py      # JpaRepository            │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│  Database Layer (PostgreSQL)                                │
│  └── Tabella: todos                                         │
└─────────────────────────────────────────────────────────────┘
```

### Flusso di una Richiesta

```
Client Request (HTTP + JWT)
         ↓
┌─────────────────────────────────┐
│  Router (todo_router.py)        │
│  - Estrae email dal JWT         │
│  - Inietta TodoService          │
└─────────────────────────────────┘
         ↓
┌─────────────────────────────────┐
│  Service (todo_service.py)      │
│  - Business logic               │
│  - Validazioni                  │
│  - Conversione DTO ↔ Entity     │
└─────────────────────────────────┘
         ↓
┌─────────────────────────────────┐
│  Repository (todo_repository.py)│
│  - Query al database            │
│  - Operazioni CRUD              │
└─────────────────────────────────┘
         ↓
┌─────────────────────────────────┐
│  Database (PostgreSQL)          │
│  - Tabella: todos               │
└─────────────────────────────────┘
```

---

## 🛠️ Tecnologie

| Categoria | Tecnologia | Versione |
|-----------|------------|----------|
| **Framework** | FastAPI | 0.131+ |
| **Server** | Uvicorn | 0.41+ |
| **Database** | PostgreSQL | 14+ |
| **ORM** | SQLAlchemy | 2.0+ |
| **Validazione** | Pydantic | 2.0+ |
| **Security** | python-jose, passlib | 3.5+, 1.7+ |
| **Migrazioni** | Alembic | 1.18+ |
| **Documentazione** | Sphinx | 9.1+ |
| **Python** | CPython | 3.13 |

---

## 📁 Struttura del Progetto

```
todo-fastapi/
├── todoapp/
│   ├── app/
│   │   ├── core/                 # Infrastructure
│   │   │   ├── config.py         # Configurazione (@ConfigurationProperties)
│   │   │   ├── database.py       # Database (DataSource + EntityManager)
│   │   │   └── security.py       # JWT verification (JwtDecoder)
│   │   │
│   │   ├── models/               # Entity (@Entity)
│   │   │   └── todo.py           # Todo entity
│   │   │
│   │   ├── schemas/              # DTO
│   │   │   └── todo_schemas.py   # Request/Response DTO
│   │   │
│   │   ├── repositories/         # JpaRepository
│   │   │   └── todo_repository.py
│   │   │
│   │   ├── services/             # @Service
│   │   │   └── todo_service.py
│   │   │
│   │   ├── routers/              # @RestController
│   │   │   └── v1/
│   │   │       └── endpoints/
│   │   │           ├── todo_router.py
│   │   │           └── health_router.py
│   │   │
│   │   ├── dependencies.py       # Dependency Injection
│   │   └── main.py               # Application entry point (@SpringBootApplication)
│   │
│   ├── alembic/                  # Database migrations
│   ├── tests/                    # Test suite
│   ├── .env                      # Variabili d'ambiente (NON committare!)
│   └── requirements.txt          # Dipendenze Python
│
├── docs/
│   └── sphinx/                   # Documentazione Sphinx
│       ├── conf.py
│       ├── index.rst
│       ├── modules.rst
│       ├── api_reference.rst
│       └── build.bat             # Script build documentazione
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🚀 Quick Start

### Prerequisiti

- Python 3.13+
- PostgreSQL 14+
- pip 26+

### 1. Clona il Repository

```bash
git clone https://github.com/yourusername/todo-fastapi.git
cd todo-fastapi
```

### 2. Crea Ambiente Virtuale

```bash
# Windows PowerShell
python -m venv todoappvenv
.\todoappvenv\Scripts\Activate

# Linux/Mac
python3 -m venv todoappvenv
source todoappvenv/bin/activate
```

### 3. Installa Dipendenze

```bash
pip install -r requirements.txt
```

### 4. Configura Database

```bash
# Crea database PostgreSQL
psql -U postgres
CREATE DATABASE todoapp_dev;
\q
```

### 5. Configura Variabili d'Ambiente

Crea il file `todoapp/.env`:

```bash
# ——————————————————————————————————————————
# DATABASE
# ——————————————————————————————————————————
DATABASE_URL=postgresql://postgres:1234@localhost:5432/todoapp_dev

# ——————————————————————————————————————————
# JWT - DEVE COINCIDERE CON SPRING BOOT
# ——————————————————————————————————————————
JWT_SECRET_KEY=verylongsecretkeyforhs512algorithmthatmustbeatleast32byteslong
JWT_ALGORITHM=HS384
JWT_EXPIRATION_SECONDS=86400

# ——————————————————————————————————————————
# APPLICATION
# ——————————————————————————————————————————
APP_NAME=Todo Service
API_V1_STR=/api/v1
DEBUG=True

# ——————————————————————————————————————————
# SPRING BOOT INTEGRATION
# ——————————————————————————————————————————
SPRING_AUTH_URL=http://localhost:8080
INTERNAL_SERVICE_TOKEN=service-to-service-secret-key
```

### 6. Avvia il Server

```bash
# Dalla root del progetto
fastapi dev todoapp/app/main.py
```

Il server sarà disponibile su: **http://localhost:8000**

### 7. Verifica

```bash
# Health check
curl http://localhost:8000/api/v1/health/

# Documentazione interattiva
http://localhost:8000/docs
```

---

## 📡 API Endpoints

### Base URL

```
http://localhost:8000/api/v1
```

### Endpoints

| Metodo | Endpoint | Descrizione | Auth |
|--------|----------|-------------|------|
| `GET` | `/` | Health check root | ❌ |
| `GET` | `/health/` | Health status check | ❌ |
| `GET` | `/todos/` | Lista tutti i todo | ✅ |
| `GET` | `/todos/{id}` | Ottieni todo per ID | ✅ |
| `POST` | `/todos/` | Crea nuovo todo | ✅ |
| `PUT` | `/todos/{id}` | Aggiorna todo | ✅ |
| `DELETE` | `/todos/{id}` | Elimina todo | ✅ |

### Esempi

#### 1. Health Check

```bash
curl http://localhost:8000/api/v1/health/
```

**Response:**
```json
{
  "status": "healthy",
  "statusCode": 200
}
```

#### 2. Lista Todo (con autenticazione)

```bash
curl -X GET "http://localhost:8000/api/v1/todos/" \
  -H "Authorization: Bearer <JWT_TOKEN>"
```

**Response:**
```json
[
  {
    "id": 1,
    "title": "Completa documentazione",
    "description": "Scrivere README.md",
    "priority": 8,
    "complete": false,
    "owner_email": "user@example.com",
    "created_at": "2026-02-25T10:00:00Z",
    "updated_at": null
  }
]
```

#### 3. Crea Todo

```bash
curl -X POST "http://localhost:8000/api/v1/todos/" \
  -H "Authorization: Bearer <JWT_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Nuovo todo",
    "description": "Descrizione",
    "priority": 5
  }'
```

---

## 🔐 Autenticazione

### Come Funziona

1. **Spring Boot** autentica l'utente e genera JWT
2. **Client** riceve il token e lo usa nelle richieste
3. **FastAPI** verifica il token (firma + scadenza) ed estrae l'email

### Header Richiesto

```http
Authorization: Bearer <JWT_TOKEN>
```

### Token JWT Structure

```json
{
  "sub": "user@example.com",
  "iat": 1771845816,
  "exp": 1771932216
}
```

| Claim | Descrizione |
|-------|-------------|
| `sub` | Email utente (identificativo) |
| `iat` | Timestamp emissione |
| `exp` | Timestamp scadenza |

### Ottenere un Token

Il token deve essere generato dal microservizio Spring Boot:

```bash
# Spring Boot endpoint (esempio)
curl -X POST "http://localhost:8080/api/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "password123"
  }'
```

---

## 🔗 Integrazione Spring Boot

### Configurazione Condivisa

| Parametro | Spring Boot | FastAPI |
|-----------|-------------|---------|
| JWT Secret | `jwt.secret` | `JWT_SECRET_KEY` |
| JWT Algorithm | `jwt.algorithm` | `JWT_ALGORITHM` |

### Spring Boot application.properties

```properties
# JWT Configuration
jwt.secret=verylongsecretkeyforhs512algorithmthatmustbeatleast32byteslong
jwt.algorithm=HS384
jwt.expiration=86400
```

### FastAPI .env

```bash
JWT_SECRET_KEY=verylongsecretkeyforhs512algorithmthatmustbeatleast32byteslong
JWT_ALGORITHM=HS384
JWT_EXPIRATION_SECONDS=86400
```

### Comunicazione tra Servizi

Attualmente la comunicazione è **indiretta via JWT**. Per comunicazione diretta (opzionale):

```python
# Esempio: Validazione utente su Spring Boot
import httpx

async def validate_user(email: str) -> bool:
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{settings.SPRING_AUTH_URL}/api/users/{email}",
            headers={"Internal-Token": settings.INTERNAL_SERVICE_TOKEN}
        )
        return response.status_code == 200
```

---

## 📚 Documentazione

### Documentazione Sphinx

La documentazione è generata automaticamente con Sphinx (come Javadoc).

```bash
cd docs/sphinx
build.bat
```

La documentazione HTML sarà in: `docs/sphinx/_build/html/index.html`

### Documentazione Interattiva

FastAPI genera automaticamente documentazione OpenAPI:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

## 🧪 Testing

### Esegui Test

```bash
# Dalla cartella todoapp/
pytest tests/ -v
```

### Test di Esempio

```python
# tests/test_todos.py
from fastapi.testclient import TestClient
from todoapp.app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/api/v1/health/")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
```

---

## 🚀 Deployment

### Docker (Opzionale)

```bash
# Build immagine
docker build -t todo-fastapi .

# Run container
docker run -p 8000:8000 \
  -e DATABASE_URL=postgresql://user:pass@db:5432/todoapp \
  -e JWT_SECRET_KEY=your-secret-key \
  todo-fastapi
```

### Variabili d'Ambiente per Produzione

```bash
# Produzione (usa variabili d'ambiente, non file .env)
export DATABASE_URL="postgresql://prod-server/db"
export JWT_SECRET_KEY="prod-secret-key"
export DEBUG=False

# Avvia
fastapi run todoapp/app/main.py
```

---

## 🔧 Troubleshooting

### Errore: `ModuleNotFoundError: No module named 'todoapp'`

**Soluzione:** Assicurati che tutti i `__init__.py` esistano:

```bash
# Verifica
ls todoapp/app/__init__.py
ls todoapp/app/core/__init__.py
# ... ecc per tutte le sottocartelle
```

### Errore: `ValidationError: Extra inputs are not permitted`

**Soluzione:** Il file `.env` ha variabili non definite in `config.py`. Aggiungi i campi mancanti o rimuovi le variabili extra.

### Errore: `Could not validate credentials` (401)

**Possibili cause:**
1. Token JWT scaduto
2. `JWT_SECRET_KEY` diversa tra Spring Boot e FastAPI
3. Token malformato

**Soluzione:** Verifica che la `JWT_SECRET_KEY` sia identica in entrambi i servizi.

### Errore: `Connection refused` al database

**Soluzione:**
1. Verifica che PostgreSQL sia in esecuzione
2. Controlla `DATABASE_URL` nel file `.env`
3. Verifica credenziali e nome database

---

## 📊 Mapping Spring Boot → FastAPI

| Spring Boot | FastAPI | Note |
|-------------|---------|------|
| `@SpringBootApplication` | `main.py` | Entry point |
| `@RestController` | `APIRouter` | Controller layer |
| `@Service` | `class TodoService` | Business logic |
| `JpaRepository` | `class TodoRepository` | Data access |
| `@Entity` | `class Todo(Base)` | ORM model |
| `DTO` | `class TodoSchema(BaseModel)` | Data validation |
| `@Autowired` | `Depends()` | Dependency injection |
| `@Value` | `settings.XXX` | Configuration |
| `JwtDecoder` | `verify_token()` | JWT verification |
| `@AuthenticationPrincipal` | `get_current_user_email()` | User identity |

---

## 🤝 Contributing

1. Fork il repository
2. Crea un branch per la feature (`git checkout -b feature/AmazingFeature`)
3. Commit le modifiche (`git commit -m 'Add some AmazingFeature'`)
4. Push sul branch (`git push origin feature/AmazingFeature`)
5. Apri una Pull Request

---

## 📄 License

Copyright © 2026 Todo Team. Tutti i diritti riservati.

---

## 📞 Support

Per domande o problemi:
- 📧 Email: support@example.com
- 💬 Issues: [GitHub Issues](https://github.com/yourusername/todo-fastapi/issues)

---

## 🎯 Prossimi Passi

- [ ] Implementare comunicazione HTTP diretta con Spring Boot
- [ ] Aggiungere webhook per sync utenti
- [ ] Implementare pagination per lista todo
- [ ] Aggiungere filtri e ordinamento
- [ ] Integrare Sentry per monitoring errori

---

**Build con ❤️ usando FastAPI e Python**
