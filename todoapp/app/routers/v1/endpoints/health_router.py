"""
Health Check Controller (Router)

Endpoint per verificare lo stato dell'applicazione.
Equivalente agli endpoint /actuator/health in Spring Boot.
"""
from fastapi import APIRouter, status

# ─── Definizione Router ───
# Il prefix è definito in main.py: /api/v1/health
router = APIRouter()


# ─── GET /api/v1/health/ ───
@router.get(
    "/health",
    status_code=status.HTTP_200_OK,
    summary="Health Check",
    description="Verifica che l'applicazione sia in esecuzione"
)
async def health_check():
    """
    Endpoint di health check.
    
    Returns:
        dict: Stato dell'applicazione
            - status: "healthy" se l'app è in esecuzione
            - statusCode: 200
    """
    return {"status": "healthy", "statusCode": 200}
