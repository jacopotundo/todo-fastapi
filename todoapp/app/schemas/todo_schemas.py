"""
Todo DTO (Data Transfer Objects)

Schema Pydantic per validazione e serializzazione dei dati.
Equivalente ai DTO in Spring Boot.
"""
from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from typing import Optional


class TodoBase(BaseModel):
    """
    Schema base per Todo con campi comuni.

    Equivalente a @MappedSuperclass in JPA.
    Usato come base per TodoCreate e TodoResponse.

    Attributes:
        title: Titolo del todo (1-200 caratteri)
        description: Descrizione opzionale (max 500 caratteri)
        priority: Priorità da 1 (bassa) a 10 (alta), default 5
    """
    title: str = Field(
        ...,
        min_length=1,
        max_length=200,
        description="Titolo del todo"
    )
    description: Optional[str] = Field(
        default=None,
        max_length=500,
        description="Descrizione opzionale del todo"
    )
    priority: int = Field(
        default=5,
        ge=1,
        le=10,
        description="Priorità da 1 a 10"
    )


class TodoCreate(TodoBase):
    """
    Schema per la creazione di un todo.

    Equivalente a DTO di input in Spring.
    Usato per validare il body delle richieste POST.

    Note:
        - Eredita title, description, priority da TodoBase
        - complete è sempre False alla creazione (gestito dal service)
        - owner_email è estratto dal JWT (non dal body)
    """
    pass


class TodoUpdate(BaseModel):
    """
    Schema per l'aggiornamento di un todo.

    Equivalente a DTO di update in Spring.
    Tutti i campi sono opzionali per supportare update parziali (PATCH-like).

    Attributes:
        title: Nuovo titolo (opzionale)
        description: Nuova descrizione (opzionale)
        priority: Nuova priorità (opzionale)
        complete: Stato completamento (opzionale)
    """
    title: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=200,
        description="Nuovo titolo"
    )
    description: Optional[str] = Field(
        default=None,
        max_length=500,
        description="Nuova descrizione"
    )
    priority: Optional[int] = Field(
        default=None,
        ge=1,
        le=10,
        description="Nuova priorità"
    )
    complete: Optional[bool] = Field(
        default=None,
        description="Stato di completamento"
    )


class TodoResponse(TodoBase):
    """
    Schema di risposta per i todo.

    Equivalente a DTO di output in Spring.
    Usato per serializzare le risposte JSON.

    Attributes:
        id: ID univoco del todo
        title: Titolo del todo
        description: Descrizione del todo
        priority: Priorità del todo
        complete: Stato di completamento
        owner_email: Email del proprietario
        created_at: Timestamp di creazione
        updated_at: Timestamp ultimo aggiornamento (None se mai modificato)

    Config:
        from_attributes: Permette conversione da SQLAlchemy model
    """
    model_config = ConfigDict(from_attributes=True)

    id: int
    complete: bool
    owner_email: str
    created_at: datetime
    updated_at: Optional[datetime] = None
