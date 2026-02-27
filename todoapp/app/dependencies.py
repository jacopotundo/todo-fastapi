"""
Dependency Injection Module

Contiene le funzioni per l'iniezione delle dipendenze FastAPI.
Equivalente ai filtri Spring Security e @Autowired.
"""
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from todoapp.app.core.database import get_db
from todoapp.app.core.security import verify_token
from todoapp.app.repositories.todo_repository import TodoRepository
from todoapp.app.services.todo_service import TodoService

# ─── Security Schemes ───
security = HTTPBearer(description="JWT Bearer token")


# ─── Authentication Dependencies ───
def get_current_user_email(
    credentials: HTTPAuthorizationCredentials = Depends(security)
) -> str:
    """
    Estrae l'email dell'utente dal token JWT.

    Equivalente a @AuthenticationPrincipal in Spring Security.

    Args:
        credentials: Credenziali HTTP Bearer (token JWT)

    Returns:
        str: Email dell'utente (claim 'sub' del JWT)

    Raises:
        HTTPException: 401 se il token è invalido o scaduto
    """
    token = credentials.credentials
    payload = verify_token(token)
    email = payload.get("sub")

    if email is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token: missing 'sub' claim",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return email


# ─── Database Dependencies ───
def get_todo_service(
    db: Session = Depends(get_db)
) -> TodoService:
    """
    Factory per TodoService con dependency injection.

    Equivalente a @Autowired TodoService in Spring Boot.

    Args:
        db: Sessione database (injectata da get_db)

    Returns:
        TodoService: Istanza configurata con repository
    """
    repository = TodoRepository(db)
    return TodoService(repository)