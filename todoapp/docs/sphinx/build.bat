@echo off
REM ========================================
REM   Build Documentazione Sphinx
REM   Generazione automatica stile Javadoc
REM ========================================

echo.
echo ========================================
echo   Build Documentazione Sphinx
echo ========================================
echo.

REM Imposta directory corrente
cd /d "%~dp0"

REM Pulisci build precedente
echo [1/3] Pulizia build precedente...
if exist "_build" rmdir /s /q "_build"
echo       Done.

REM Esegui build Sphinx
echo.
echo [2/3] Generazione documentazione automatica...
echo       La documentazione e' estratta dalle docstring
sphinx-build -b html -d _build/doctrees . _build/html

if errorlevel 1 (
    echo.
    echo ========================================
    echo   ERRORE: Build fallita!
    echo ========================================
    exit /b 1
)

echo       Done.

REM Apri documentazione
echo.
echo [3/3] Apertura documentazione...
start "" "%CD%\_build\html\index.html"

echo.
echo ========================================
echo   Build completato con successo!
echo ========================================
echo.
echo   Documentazione disponibile in:
echo   %CD%\_build\html\
echo.
echo   Pagine generate:
echo   - index.html         (Home)
echo   - modules.html       (API Reference automatica)
echo   - core.html          (Core: config, database, security)
echo   - models.html        (Models: Todo entity)
echo   - schemas.html       (Schemas: DTO)
echo   - repositories.html  (Repositories: TodoRepository)
echo   - services.html      (Services: TodoService)
echo   - routers.html       (Routers: API endpoints)
echo   - dependencies.html  (Dependencies: DI functions)
echo   - main.html          (Main: Application entry)
echo.
echo   Per aprire manualmente:
echo   start _build\html\index.html
echo.
