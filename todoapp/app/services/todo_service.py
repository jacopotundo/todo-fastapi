"""
Todo Service Layer

Contiene la business logic per la gestione dei todo.
Equivalente a una classe @Service in Spring Boot.
"""
from fastapi import HTTPException, status
from typing import List

from todoapp.app.repositories.todo_repository import TodoRepository
from todoapp.app.schemas.todo_schemas import TodoCreate, TodoUpdate, TodoResponse
from todoapp.app.models.todo import Todo


class TodoService:
    """
    Service per operazioni business sui todo.
    
    Coordina le operazioni tra controller e repository,
    gestendo validazioni e trasformazione DTO ↔ Entity.
    
    Attributes:
        repository: TodoRepository per accesso ai dati
    """

    def __init__(self, repository: TodoRepository):
        """
        Inizializza il service con il repository.
        
        Args:
            repository: Istaza di TodoRepository per accesso DB
        """
        self.repository = repository

    def get_all_by_user(self, owner_email: str) -> List[TodoResponse]:
        """
        Ottiene tutti i todo di un utente.
        
        Args:
            owner_email: Email dell'utente (da JWT)
            
        Returns:
            List[TodoResponse]: Lista di todo convertiti in DTO
        """
        todos = self.repository.find_by_owner(owner_email)
        return [TodoResponse.model_validate(todo) for todo in todos]

    def get_by_id(self, todo_id: int, owner_email: str) -> TodoResponse:
        """
        Ottiene un todo per ID con verifica ownership.
        
        Args:
            todo_id: ID del todo
            owner_email: Email dell'utente per verifica ownership
            
        Returns:
            TodoResponse: Todo convertito in DTO
            
        Raises:
            HTTPException: 404 se il todo non esiste o non appartiene all'utente
        """
        todo = self.repository.find_by_id_and_owner(todo_id, owner_email)
        
        if not todo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Todo not found or access denied"
            )
        
        return TodoResponse.model_validate(todo)

    def create(self, todo_in: TodoCreate, owner_email: str) -> TodoResponse:
        """
        Crea un nuovo todo.
        
        Args:
            todo_in: DTO con dati del todo da creare
            owner_email: Email dell'utente (da JWT, impostata come owner)
            
        Returns:
            TodoResponse: Todo creato con ID e timestamp
            
        Note:
            - complete è sempre False alla creazione
            - owner_email è estratto dal JWT, non dal body (security)
        """
        todo = Todo(
            title=todo_in.title,
            description=todo_in.description,
            priority=todo_in.priority,
            complete=False,  # Sempre False alla creazione
            owner_email=owner_email  # Preso dal JWT
        )
        
        saved = self.repository.save(todo)
        return TodoResponse.model_validate(saved)

    def update(self, todo_id: int, todo_in: TodoUpdate, owner_email: str) -> TodoResponse:
        """
        Aggiorna un todo esistente (PATCH-like).
        
        Args:
            todo_id: ID del todo da aggiornare
            todo_in: DTO con campi da aggiornare (solo quelli impostati)
            owner_email: Email dell'utente per verifica ownership
            
        Returns:
            TodoResponse: Todo aggiornato
            
        Raises:
            HTTPException: 404 se il todo non esiste o non appartiene all'utente
            
        Note:
            - Aggiorna solo i campi forniti (exclude_unset=True)
            - Blocca il cambio di owner_email (security)
        """
        todo = self.repository.find_by_id_and_owner(todo_id, owner_email)
        
        if not todo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Todo not found or access denied"
            )
        
        # Aggiorna solo i campi forniti
        update_data = todo_in.model_dump(exclude_unset=True)
        
        for field, value in update_data.items():
            # nega la modifica owner_email
            if field != "owner_email":
                setattr(todo, field, value)
        
        saved = self.repository.save(todo)
        return TodoResponse.model_validate(saved)

    def delete(self, todo_id: int, owner_email: str) -> None:
        """
        Elimina un todo.
        
        Args:
            todo_id: ID del todo da eliminare
            owner_email: Email dell'utente per verifica ownership
            
        Raises:
            HTTPException: 404 se il todo non esiste o non appartiene all'utente
        """
        todo = self.repository.find_by_id_and_owner(todo_id, owner_email)
        
        if not todo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Todo not found or access denied"
            )
        
        self.repository.delete(todo)
