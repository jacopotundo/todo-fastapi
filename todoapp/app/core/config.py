"""
Application Configuration Module

Gestisce la configurazione dell'applicazione tramite variabili d'ambiente.
Equivalente a @ConfigurationProperties + application.properties in Spring Boot.

Example:
    ```python
    from todoapp.app.core.config import settings
    
    db_url = settings.DATABASE_URL
    jwt_secret = settings.JWT_SECRET_KEY
    ```
"""
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """
    Configurazione dell'applicazione.
    
    Carica le proprietà da variabili d'ambiente o file .env.
    I valori default sono usati se le variabili non sono definite.
    
    Equivalente a:
    ```java
    @ConfigurationProperties(prefix = "app")
    public class AppProperties { ... }
    ```
    
    Attributes:
        DATABASE_URL: URL connessione database PostgreSQL
        JWT_SECRET_KEY: Chiave segreta per firma JWT (min 32 bytes)
        JWT_ALGORITHM: Algoritmo di firma JWT (default: HS384)
        APP_NAME: Nome dell'applicazione
        APP_V1_STR: Prefisso per le route API v1 (default: /api/v1)
    
    Config:
        env_file: .env nella root del progetto
        case_sensitive: True (le variabili sono case-sensitive)
    """
    
    # ─── Database Configuration ───
    DATABASE_URL: str = "postgresql://postgres:1234@localhost:5432/todoapp_dev"
    
    # ─── Security Configuration ───
    JWT_SECRET_KEY: str = "verylongsecretkeyforhs512algorithmthatmustbeatleast32byteslong"
    JWT_ALGORITHM: str = "HS384"
    JWT_EXPIRATION_SECONDS: int = 86400  # 24 ore

    # ─── Application Configuration ───
    APP_NAME: str = "Todo Service"
    API_V1_STR: str = "/api/v1"  # ← Corretto: API_V1_STR (come nel .env)
    DEBUG: bool = False

    # ─── Spring Boot Integration ───
    SPRING_AUTH_URL: str = "http://localhost:8080"
    INTERNAL_SERVICE_TOKEN: str = "service-to-service-secret-key"
    
    class Config:
        """Configurazione Pydantic per caricamento variabili d'ambiente."""
        env_file = "todoapp/.env"  # ← Percorso corretto dalla root del progetto
        case_sensitive = True

settings = Settings()

# @lru_cache()
# def get_settings() -> Settings:
#     """
#     Factory per Settings con pattern singleton.
    
#     Equivalente a bean @Configuration singleton in Spring.
#     Usa @lru_cache per creare una sola istanza cached.
    
#     Returns:
#         Settings: Istanza singleton della configurazione
    
#     Example:
#         ```python
#         settings = get_settings()
#         settings2 = get_settings()  # Stessa istanza (cached)
#         settings is settings2  # True
#         ```
#     """
#     return Settings()


# Istanza singleton globale
# settings = get_settings()
