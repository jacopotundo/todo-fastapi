"""
Todo Repository Layer

Gestisce l'accesso ai dati per l'entità Todo.
Equivalente a JpaRepository in Spring Data JPA.
"""
from sqlalchemy.orm import Session
from typing import List, Optional

from todoapp.app.models.todo import Todo


class TodoRepository:
    """
    Repository per operazioni CRUD su Todo.
    
    Tutti i metodi accettano owner_email per garantire l'ownership
    dei todo (multi-tenant logico).
    
    Attributes:
        db: Sessione SQLAlchemy per operazioni database
    """

    def __init__(self, db: Session):
        """
        Inizializza il repository con la sessione database.
        
        Args:
            db: Sessione SQLAlchemy
        """
        self.db = db

    def find_by_owner(self, owner_email: str) -> List[Todo]:
        """
        Trova tutti i todo di un utente.
        
        Equivalente a: SELECT * FROM todos WHERE owner_email = ?
        
        Args:
            owner_email: Email del proprietario
            
        Returns:
            List[Todo]: Lista di todo dell'utente
        """
        return self.db.query(Todo).filter(
            Todo.owner_email == owner_email
        ).all()

    def find_by_id_and_owner(self, todo_id: int, owner_email: str) -> Optional[Todo]:
        """
        Trova un todo per ID con verifica ownership.
        
        Equivalente a: SELECT * FROM todos WHERE id = ? AND owner_email = ?
        
        Args:
            todo_id: ID del todo
            owner_email: Email del proprietario per verifica
            
        Returns:
            Optional[Todo]: Il todo se trovato, None altrimenti
            
        Note:
            Restituisce None se:
            - Il todo non esiste
            - Il todo esiste ma appartiene a un altro utente
        """
        return self.db.query(Todo).filter(
            Todo.id == todo_id,
            Todo.owner_email == owner_email
        ).first()

    def save(self, todo: Todo) -> Todo:
        """
        Salva o aggiorna un todo.
        
        Equivalente a JpaRepository.save() in Spring Data JPA.
        
        Args:
            todo: Entità Todo da salvare
            
        Returns:
            Todo: Entità salvata con ID e timestamp aggiornati
            
        Note:
            - Se todo.id è None: INSERT (nuovo record)
            - Se todo.id esiste: UPDATE (merge dei campi)
            - Esegue commit della transazione
            - Esegue refresh per ottenere campi generati (id, timestamps)
        """
        if todo.id is None:
            # INSERT: nuovo record
            self.db.add(todo)
        else:
            # UPDATE: merge dei campi modificati
            existing = self.db.query(Todo).filter(Todo.id == todo.id).first()
            
            if existing:
                for key, value in todo.__dict__.items():
                    # Salta campi interni e read-only
                    if not key.startswith('_') and key not in ['id', 'created_at', 'updated_at']:
                        setattr(existing, key, value)
                todo = existing
        
        self.db.commit()
        self.db.refresh(todo)
        return todo

    def delete(self, todo: Todo) -> None:
        """
        Elimina un todo.
        
        Equivalente a JpaRepository.delete() in Spring Data JPA.
        
        Args:
            todo: Entità Todo da eliminare
            
        Note:
            - Esegue commit della transazione
        """
        self.db.delete(todo)
        self.db.commit()
