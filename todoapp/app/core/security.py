"""
Security Module - JWT Token Verification

Gestisce la verifica dei token JWT generati da Spring Boot.
Equivalente a JwtDecoder + OncePerRequestFilter in Spring Security.

Example:
    ```python
    from todoapp.app.core.security import verify_token
    
    # Verifica token
    payload = verify_token("eyJhbGciOiJIUzM4NCJ9...")
    email = payload.get("sub")  # Email utente
    ```
"""
from jose import JWTError, jwt
from fastapi import HTTPException, status

from todoapp.app.core.config import settings

# ─── JWT Configuration ───
# Algoritmo di firma (deve coincidere con Spring Boot)
ALGORITHM = "HS384"


def verify_token(token: str) -> dict:
    """
    Verifica e decodifica un token JWT generato da Spring Boot.
    
    Equivalente a:
    ```java
    JwtDecoder.decode(token)
    ```
    
    Args:
        token: Token JWT (senza prefisso "Bearer ")
        
    Returns:
        dict: Payload del token con claim:
            - sub: Email dell'utente (claim principale)
            - iat: Timestamp emissione
            - exp: Timestamp scadenza
            
    Raises:
        HTTPException: 401 se il token è:
            - Invalido (firma non valida)
            - Scaduto (exp < tempo corrente)
            - Mancante del claim 'sub'
    
    Example:
        ```python
        payload = verify_token(token)
        email = payload.get("sub")  # "user@example.com"
        ```
    
    Note:
        - JWT_SECRET_KEY deve coincidere con Spring Boot
        - verify_exp: True (verifica scadenza)
        - verify_aud: False (claim 'aud' non presente)
    """
    try:
        payload = jwt.decode(
            token,
            settings.JWT_SECRET_KEY,  # Deve coincidere con Spring Boot!
            algorithms=[ALGORITHM],
            options={"verify_exp": True, "verify_aud": False}
        )
        
        # Estrai email dal claim 'sub'
        email = payload.get("sub")
        
        if email is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token: missing 'sub' claim",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        return payload
        
    except JWTError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
