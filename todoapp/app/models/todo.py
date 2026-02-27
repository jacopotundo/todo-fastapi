"""
Todo Entity Model

Modello SQLAlchemy per l'entità Todo.
Equivalente a @Entity in JPA.
"""
from sqlalchemy import Boolean, Column, DateTime, Integer, String
from sqlalchemy.sql import func

from todoapp.app.core.database import Base


class Todo(Base):
    """
    Entità Todo per persistenza su database.
    
    Equivalente a:
    ```java
    @Entity
    @Table(name = "todos")
    public class Todo { ... }
    ```
    
    Attributes:
        id: Chiave primaria auto-incrementale
        title: Titolo del todo (NOT NULL, max 150 caratteri)
        description: Descrizione opzionale (max 300 caratteri)
        priority: Priorità da 1 a 10 (default 5, NOT NULL)
        complete: Stato completamento (default False, NOT NULL)
        owner_id: ID utente (deprecato, non utilizzare)
        owner_email: Email proprietario (NOT NULL, indexed per performance)
        created_at: Timestamp creazione (auto-generato)
        updated_at: Timestamp aggiornamento (auto-update)
    
    Table:
        Name: todos
        Indexes: id (PK), owner_email
    
    Note:
        - owner_email è usato per multi-tenancy logico
        - Non c'è foreign key perché users è su un altro database (Spring Boot)
        - La validazione dell'utente è fatta da Spring Boot all'autenticazione
    """
    __tablename__ = 'todos'
    
    # ─── Primary Key ───
    id = Column(
        Integer,
        primary_key=True,
        index=True,
        comment="Chiave primaria auto-incrementale"
    )
    
    # ─── Data Fields ───
    title = Column(
        String(150),
        nullable=False,
        comment="Titolo del todo"
    )
    
    description = Column(
        String(300),
        nullable=True,
        comment="Descrizione opzionale"
    )
    
    priority = Column(
        Integer,
        default=5,
        nullable=False,
        comment="Priorità da 1 a 10"
    )
    
    complete = Column(
        Boolean,
        default=False,
        nullable=False,
        comment="Stato di completamento"
    )
    
    # ─── Ownership (Logical Reference) ───
    owner_id = Column(
        String,
        nullable=True,
        comment="ID utente (DEPRECATO - usare owner_email)"
    )
    
    owner_email = Column(
        String(255),
        nullable=False,
        index=True,
        comment="Email proprietario (da JWT Spring Boot)"
    )
    
    # ─── Audit Fields ───
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        comment="Timestamp creazione (auto)"
    )
    
    updated_at = Column(
        DateTime(timezone=True),
        onupdate=func.now(),
        comment="Timestamp ultimo aggiornamento (auto-update)"
    )
