"""
Todo FastAPI Application - Entry Point

Equivalente alla classe @SpringBootApplication in Spring Boot.
Configura l'applicazione, il database e registra i controller (router).
"""
from fastapi import FastAPI
from todoapp.app.core.config import settings
from todoapp.app.core.database import Base, engine
from todoapp.app.routers.v1.endpoints.todo_router import router as todo_router
from todoapp.app.routers.v1.endpoints.health_router import router as health_router

# ─── Inizializzazione Database ───
# Crea le tabelle se non esistono (equivalente a spring.jpa.hibernate.ddl-auto)
Base.metadata.create_all(bind=engine)

# ─── Creazione Applicazione ───
app = FastAPI(
    title=settings.APP_NAME,
    description="Todo API Service - Microservizio per la gestione dei todo",
    version="1.0.0",
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# ─── Registrazione Controller (Router) ───
# Equivalente a @ComponentScan che rileva i @RestController
app.include_router(
    todo_router,
    prefix=f"{settings.API_V1_STR}/todos",
    tags=["TODO Manager"]
)
app.include_router(
    health_router,
    # prefix=f"{settings.API_V1_STR}/health",
    tags=["Health Status Check"]
)
