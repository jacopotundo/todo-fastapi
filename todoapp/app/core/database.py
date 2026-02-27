"""
Database Configuration Module

Configura la connessione al database e la sessione SQLAlchemy.
Equivalente a DataSource + EntityManagerFactory in Spring Boot.

Example:
    ```python
    from todoapp.app.core.database import Base, engine, get_db
    
    # Crea tabelle
    Base.metadata.create_all(bind=engine)
    
    # Usa sessione
    db = next(get_db())
    try:
        # operazioni...
        db.commit()
    finally:
        db.close()
    ```
"""
from typing import Iterator
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session

from todoapp.app.core.config import settings

# ─── Database Engine ───
# Pool di connessioni PostgreSQL
# Equivalente a DataSource in Spring Boot
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True  # Verifica connessioni prima dell'uso
)

# ─── Session Factory ───
# Fabbrica di sessioni database
# Equivalente a EntityManagerFactory in Spring Boot
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# ─── Base Class per Modelli ───
# Classe base per tutti i modelli ORM
# Equivalente a @MappedSuperclass in JPA
Base = declarative_base()


def get_db() -> Iterator[Session]:
    """
    Dependency per iniettare la sessione database nei repository.
    
    Equivalente a @Autowired EntityManager in Spring Boot.
    Usa yield per garantire la chiusura della sessione (try/finally).
    
    Yields:
        Session: Sessione database per operazioni CRUD
    
    Raises:
        Exception: Propaga eccezioni database
    
    Example:
        ```python
        @router.get("/todos")
        def get_todos(db: Session = Depends(get_db)):
            return db.query(Todo).all()
        ```
    
    Note:
        - La sessione è chiusa automaticamente dopo la richiesta
        - Autocommit disabilitato per transazioni manuali
        - Autoflush disabilitato per controllo esplicito
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
