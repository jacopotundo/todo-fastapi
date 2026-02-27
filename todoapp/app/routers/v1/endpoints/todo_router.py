"""
Todo Controller (Router)

Gestisce le richieste HTTP per i todo.
Equivalente a @RestController in Spring Boot.
"""
from fastapi import APIRouter, Depends, status
from typing import List

from todoapp.app.dependencies import get_current_user_email, get_todo_service
from todoapp.app.services.todo_service import TodoService
from todoapp.app.schemas.todo_schemas import TodoCreate, TodoUpdate, TodoResponse

# ─── Definizione Router ───
# Il prefix è definito in main.py: /api/v1/todos
router = APIRouter()

# ─── GET /api/v1/todos ───
@router.get(
    "",
    response_model=List[TodoResponse],
    summary="Get All Todos",
    description="Recupera tutti i todo dell'utente autenticato"
)
def get_all_todos(
    current_user_email: str = Depends(get_current_user_email),
    service: TodoService = Depends(get_todo_service)
):
    """
    Lista tutti i todo dell'utente corrente.
    
    - **current_user_email**: Email estratta dal JWT (automatico)
    - **service**: TodoService injectato (automatico)
    
    Returns:
        List[TodoResponse]: Lista di todo dell'utente
    """
    return service.get_all_by_user(current_user_email)


# ─── GET /api/v1/todos/{todo_id} ───
@router.get(
    "/{todo_id}",
    response_model=TodoResponse,
    summary="Get Todo By ID",
    description="Recupera un todo specifico per ID"
)
def get_todo(
    todo_id: int,
    current_user_email: str = Depends(get_current_user_email),
    service: TodoService = Depends(get_todo_service)
):
    """
    Ottiene un todo specifico per ID.
    
    - **todo_id**: ID del todo da recuperare
    - **current_user_email**: Email dell'utente (verifica ownership)
    
    Returns:
        TodoResponse: Il todo richiesto
        
    Raises:
        HTTPException: 404 se il todo non esiste o non appartiene all'utente
    """
    return service.get_by_id(todo_id, current_user_email)


# ─── POST /api/v1/todos ───
@router.post(
    "",
    response_model=TodoResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create Todo",
    description="Crea un nuovo todo"
)
def create_todo(
    todo_in: TodoCreate,
    current_user_email: str = Depends(get_current_user_email),
    service: TodoService = Depends(get_todo_service)
):
    """
    Crea un nuovo todo.
    
    - **todo_in**: Dati del todo da creare (title, description, priority)
    - **current_user_email**: Email dell'utente (impostata automaticamente come owner)
    
    Returns:
        TodoResponse: Il todo creato con ID e timestamp
        
    Note:
        - Il campo `complete` è sempre False alla creazione
        - L'`owner_email` è estratto dal JWT, non dal body
    """
    return service.create(todo_in, current_user_email)


# ─── PUT /api/v1/todos/{todo_id} ───
@router.put(
    "/{todo_id}",
    response_model=TodoResponse,
    summary="Update Todo",
    description="Aggiorna un todo esistente"
)
def update_todo(
    todo_id: int,
    todo_in: TodoUpdate,
    current_user_email: str = Depends(get_current_user_email),
    service: TodoService = Depends(get_todo_service)
):
    """
    Aggiorna un todo esistente.
    
    - **todo_id**: ID del todo da aggiornare
    - **todo_in**: Campi da aggiornare (solo quelli forniti)
    - **current_user_email**: Email dell'utente (verifica ownership)
    
    Returns:
        TodoResponse: Il todo aggiornato
        
    Raises:
        HTTPException: 404 se il todo non esiste o non appartiene all'utente
        
    Note:
        - Aggiorna solo i campi forniti (PATCH-like)
        - Non è possibile cambiare l'owner_email
    """
    return service.update(todo_id, todo_in, current_user_email)


# ─── DELETE /api/v1/todos/{todo_id} ───
@router.delete(
    "/{todo_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete Todo",
    description="Elimina un todo esistente"
)
def delete_todo(
    todo_id: int,
    current_user_email: str = Depends(get_current_user_email),
    service: TodoService = Depends(get_todo_service)
):
    """
    Elimina un todo esistente.
    
    - **todo_id**: ID del todo da eliminare
    - **current_user_email**: Email dell'utente (verifica ownership)
    
    Returns:
        None: HTTP 204 No Content
        
    Raises:
        HTTPException: 404 se il todo non esiste o non appartiene all'utente
    """
    service.delete(todo_id, current_user_email)
