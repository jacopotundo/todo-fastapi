==================================
Todo FastAPI Service - Documentazione
==================================

.. image:: https://img.shields.io/badge/version-1.0.0-blue.svg
   :alt: Version 1.0.0

Benvenuto nella documentazione del **Todo FastAPI Service**, un microservizio REST API per la gestione di todo list, sviluppato con FastAPI e SQLAlchemy.

Questa documentazione è **generata automaticamente** da Sphinx dalle docstring nel codice (come Javadoc per Java).

.. note::
   Questo servizio lavora in combinazione con un microservizio Spring Boot che gestisce l'autenticazione utenti. I token JWT sono generati da Spring Boot e verificati da FastAPI.

📋 Panoramica
=============

.. toctree::
   :maxdepth: 2
   :caption: Contenuti:

   self
   overview
   modules

🚀 Quick Start
==============

1. **Installa le dipendenze**::

     pip install -r requirements.txt

2. **Configura il database**::

     # Crea file .env nella root del progetto
     DATABASE_URL=postgresql://user:password@localhost:5432/todoapp

3. **Avvia il server**::

     fastapi dev app/main.py

4. **Apri il browser**::

     http://localhost:8000/docs

📁 Struttura del Progetto
=========================

La struttura segue il pattern architetturale di Spring Boot::

   todoapp/
   ├── app/
   │   ├── main.py              # @SpringBootApplication
   │   ├── dependencies.py      # Security filter & DI
   │   │
   │   ├── core/                # Infrastructure
   │   │   ├── config.py        # @ConfigurationProperties
   │   │   ├── database.py      # DataSource + EntityManager
   │   │   └── security.py      # JwtDecoder
   │   │
   │   ├── models/              # @Entity
   │   │   └── todo.py          # Todo entity
   │   │
   │   ├── schemas/             # DTO
   │   │   └── todo_schemas.py  # Request/Response DTO
   │   │
   │   ├── repositories/        # JpaRepository
   │   │   └── todo_repository.py
   │   │
   │   ├── services/            # @Service
   │   │   └── todo_service.py
   │   │
   │   └── routers/             # @RestController
   │       └── v1/
   │           └── endpoints/
   │               ├── todo_router.py
   │               └── health_router.py
   │
   └── docs/
       └── sphinx/              # Documentazione

🔑 Mapping Spring Boot → FastAPI
================================

+---------------------------+----------------------------------+
| Spring Boot               | FastAPI                          |
+===========================+==================================+
| ``@SpringBootApplication``| ``main.py``                      |
+---------------------------+----------------------------------+
| ``@RestController``       | ``APIRouter``                    |
+---------------------------+----------------------------------+
| ``@Service``              | ``class TodoService``            |
+---------------------------+----------------------------------+
| ``JpaRepository``         | ``class TodoRepository``         |
+---------------------------+----------------------------------+
| ``@Entity``               | ``class Todo(Base)``             |
+---------------------------+----------------------------------+
| ``DTO``                   | ``class TodoSchema(BaseModel)``  |
+---------------------------+----------------------------------+
| ``@Autowired``            | ``Depends()``                    |
+---------------------------+----------------------------------+
| ``@Value``                | ``settings.XXX``                 |
+---------------------------+----------------------------------+
| ``JwtDecoder``            | ``verify_token()``               |
+---------------------------+----------------------------------+
| ``@AuthenticationPrincipal`` | ``get_current_user_email()``  |
+---------------------------+----------------------------------+

📡 API Endpoints
================

+----------------------------+--------+----------------------------------+
| Endpoint                   | Method | Description                      |
+============================+========+==================================+
| ``/``                      | GET    | Health check root                |
+----------------------------+--------+----------------------------------+
| ``/api/v1/health``         | GET    | Health status check              |
+----------------------------+--------+----------------------------------+
| ``/api/v1/todos``          | GET    | Get all todos (authenticated)    |
+----------------------------+--------+----------------------------------+
| ``/api/v1/todos``          | POST   | Create new todo                  |
+----------------------------+--------+----------------------------------+
| ``/api/v1/todos/{id}``     | GET    | Get todo by ID                   |
+----------------------------+--------+----------------------------------+
| ``/api/v1/todos/{id}``     | PUT    | Update todo                      |
+----------------------------+--------+----------------------------------+
| ``/api/v1/todos/{id}``     | DELETE | Delete todo                      |
+----------------------------+--------+----------------------------------+

🔐 Autenticazione
=================

Tutti gli endpoint ``/api/v1/todos/*`` richiedono autenticazione tramite JWT Bearer token.

**Header richiesto**::

   Authorization: Bearer <token_jwt>

**Esempio con curl**::

   curl -X GET "http://localhost:8000/api/v1/todos" \
     -H "Authorization: Bearer eyJhbGciOiJIUzM4NCJ9..."

Il token JWT è generato dal microservizio Spring Boot dopo il login dell'utente.

📊 Modello Dati Todo
====================

.. code-block:: json

   {
     "id": 1,
     "title": "Completa documentazione",
     "description": "Scrivere la documentazione Sphinx",
     "priority": 8,
     "complete": false,
     "owner_email": "user@example.com",
     "created_at": "2026-02-24T10:00:00Z",
     "updated_at": "2026-02-24T12:00:00Z"
   }

**Campi:**

- ``title``: string (1-200 caratteri, required)
- ``description``: string (max 500 caratteri, optional)
- ``priority``: integer (1-10, default: 5)
- ``complete``: boolean (default: false)
- ``owner_email``: string (email da JWT, read-only)

🛠️ Tecnologie Utilizzate
========================

- **FastAPI** 0.131+ - Framework web moderno
- **SQLAlchemy** 2.0+ - ORM per database
- **Pydantic** 2.0+ - Validazione dati
- **python-jose** - Verifica token JWT
- **PostgreSQL** - Database relazionale
- **Sphinx** - Generatore documentazione

📄 License
==========

Copyright © 2026 Todo Team. Tutti i diritti riservati.

Indici e Tabelle
================

* :ref:`genindex`
* :ref:`modindex`
* :ref:`search`
