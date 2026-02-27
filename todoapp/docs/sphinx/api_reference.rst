=============
API Reference
=============

Documentazione completa di tutti i moduli del progetto Todo FastAPI.

.. note::
   Questa documentazione è **manuale** a causa di incompatità tra Python 3.13 e le dipendenze (FastAPI/Pydantic/SQLAlchemy).
   Quando queste librerie supporteranno pienamente Python 3.13, la documentazione potrà essere autogenerata con autodoc.

Core Module
===========

.. py:module:: app.core

Config (config.py)
------------------

.. py:class:: Settings

   Configurazione dell'applicazione tramite variabili d'ambiente.
   
   Equivalente Spring: ``@ConfigurationProperties``
   
   .. rubric:: Quando usare la factory
   
   **Progetti piccoli (consigliato):**
   
   .. code-block:: python
   
      # Semplificato - senza factory
      settings = Settings()
   
   **Progetti grandi / Testing:**
   
   .. code-block:: python
   
      # Con factory e @lru_cache
      @lru_cache()
      def get_settings() -> Settings:
          return Settings()
      
      settings = get_settings()

   .. py:attribute:: DATABASE_URL
      :type: str
      :value: postgresql://postgres:1234@localhost:5432/todoapp_dev
      
      URL di connessione al database PostgreSQL.

   .. py:attribute:: JWT_SECRET_KEY
      :type: str
      
      Chiave segreta per la firma dei token JWT.

   .. py:attribute:: JWT_ALGORITHM
      :type: str
      :value: HS384
      
      Algoritmo di firma JWT.

   .. py:attribute:: APP_NAME
      :type: str
      :value: Todo Service
      
      Nome dell'applicazione.

   .. py:attribute:: APP_V1_STR
      :type: str
      :value: /api/v1
      
      Prefisso per le route API v1.

.. py:function:: get_settings() -> Settings

   Factory per Settings con pattern singleton (@lru_cache).
   
   .. deprecated:: Per progetti piccoli
      Per progetti semplici, usa direttamente ``settings = Settings()`` senza factory.
   
   :return: Istanza singleton della configurazione
   
   .. note::
      Le chiamate successive restituiscono la stessa istanza cached (grazie a @lru_cache)
   
   .. rubric:: Equivalente Spring
   
   Simile a ``@Configuration`` + ``@Bean`` in Spring Boot, ma per progetti piccoli
   puoi usare direttamente ``Settings()`` senza factory.

Database (database.py)
----------------------

.. py:data:: engine

   Pool di connessioni SQLAlchemy.
   
   Equivalente Spring: ``DataSource``

.. py:data:: SessionLocal

   Fabbrica di sessioni database.
   
   Equivalente Spring: ``EntityManagerFactory``

.. py:data:: Base

   Classe base per modelli ORM.
   
   Equivalente Spring: ``@MappedSuperclass``

.. py:function:: get_db() -> Iterator[Session]

   Dependency per iniettare la sessione database nei route.
   
   Equivalente Spring: ``@Autowired EntityManager``
   
   :yield: Session per operazioni CRUD
   
   .. note::
      La sessione è chiusa automaticamente dopo la richiesta (yield + finally)

Security (security.py)
----------------------

.. py:function:: verify_token(token: str) -> dict

   Verifica e decodifica un token JWT generato da Spring Boot.
   
   Equivalente Spring: ``JwtDecoder.decode()``
   
   :param str token: Token JWT (senza prefisso "Bearer ")
   :return: Payload del token con claim 'sub' = email
   :raises HTTPException: 401 se token invalido o scaduto

Models Module
=============

.. py:module:: app.models

Todo Entity (todo.py)
---------------------

.. py:class:: Todo

   Entità Todo per persistenza su database.
   
   Equivalente Spring: ``@Entity(name = "todos")``
   
   Table: ``todos``
   
   .. py:attribute:: id
      :type: int
      
      Chiave primaria auto-incrementale.

   .. py:attribute:: title
      :type: str
      
      Titolo del todo (max 150 caratteri, NOT NULL).

   .. py:attribute:: description
      :type: str | None
      
      Descrizione opzionale (max 300 caratteri).

   .. py:attribute:: priority
      :type: int
      :value: 5
      
      Priorità da 1 a 10 (default: 5, NOT NULL).

   .. py:attribute:: complete
      :type: bool
      :value: False
      
      Stato completamento (default: False, NOT NULL).

   .. py:attribute:: owner_email
      :type: str
      
      Email proprietario (NOT NULL, indexed).
      
      .. note:: Riferimento logico all'utente (non FK database)

   .. py:attribute:: created_at
      :type: datetime
      
      Timestamp creazione (auto-generato).

   .. py:attribute:: updated_at
      :type: datetime | None
      
      Timestamp aggiornamento (auto-update).

Schemas Module
==============

.. py:module:: app.schemas

TodoBase
--------

.. py:class:: TodoBase

   Schema base con campi comuni per create/update.
   
   .. py:attribute:: title
      :type: str
      
      Titolo (1-200 caratteri, required)

   .. py:attribute:: description
      :type: str | None
      
      Descrizione (max 500 caratteri)

   .. py:attribute:: priority
      :type: int
      :value: 5
      
      Priorità (1-10, default: 5)

TodoCreate
----------

.. py:class:: TodoCreate

   Schema per la creazione di un todo.
   
   Equivalente Spring: DTO di input
   
   .. note::
      - Eredita title, description, priority da TodoBase
      - complete è sempre False alla creazione (gestito dal service)
      - owner_email è estratto dal JWT (non dal body)

TodoUpdate
----------

.. py:class:: TodoUpdate

   Schema per l'aggiornamento (tutti campi opzionali).
   
   Equivalente Spring: DTO di update (PATCH-like)
   
   .. py:attribute:: title
      :type: str | None

   .. py:attribute:: description
      :type: str | None

   .. py:attribute:: priority
      :type: int | None

   .. py:attribute:: complete
      :type: bool | None

TodoResponse
------------

.. py:class:: TodoResponse

   Schema di risposta per i todo.
   
   Equivalente Spring: DTO di output
   
   .. py:attribute:: id
      :type: int

   .. py:attribute:: title
      :type: str

   .. py:attribute:: description
      :type: str | None

   .. py:attribute:: priority
      :type: int

   .. py:attribute:: complete
      :type: bool

   .. py:attribute:: owner_email
      :type: str

   .. py:attribute:: created_at
      :type: datetime

   .. py:attribute:: updated_at
      :type: datetime | None
   
   .. note::
      ``model_config = ConfigDict(from_attributes=True)`` permette conversione da SQLAlchemy

Repositories Module
===================

.. py:module:: app.repositories

TodoRepository
--------------

.. py:class:: TodoRepository(db: Session)

   Repository per operazioni CRUD su Todo.
   
   Equivalente Spring: ``JpaRepository<Todo, Integer>``
   
   :param Session db: Sessione SQLAlchemy

   .. py:method:: find_by_owner(owner_email: str) -> List[Todo]
      
      Trova tutti i todo di un utente.
      
      SQL: ``SELECT * FROM todos WHERE owner_email = ?``

   .. py:method:: find_by_id_and_owner(todo_id: int, owner_email: str) -> Todo | None
      
      Trova un todo per ID con verifica ownership.
      
      SQL: ``SELECT * FROM todos WHERE id = ? AND owner_email = ?``
      
      :return: Todo se trovato, None altrimenti

   .. py:method:: save(todo: Todo) -> Todo
      
      Salva o aggiorna un todo.
      
      .. note::
         - Se todo.id è None: INSERT
         - Se todo.id esiste: UPDATE (merge campi)
         - Esegue commit e refresh

   .. py:method:: delete(todo: Todo) -> None
      
      Elimina un todo.

Services Module
===============

.. py:module:: app.services

TodoService
-----------

.. py:class:: TodoService(repository: TodoRepository)

   Service per operazioni business sui todo.
   
   Equivalente Spring: ``@Service``
   
   :param TodoRepository repository: Repository per accesso dati

   .. py:method:: get_all_by_user(owner_email: str) -> List[TodoResponse]
      
      Ottiene tutti i todo di un utente.
      
      :return: Lista di todo convertiti in DTO

   .. py:method:: get_by_id(todo_id: int, owner_email: str) -> TodoResponse
      
      Ottiene un todo per ID con verifica ownership.
      
      :raises HTTPException: 404 se non trovato o accesso negato

   .. py:method:: create(todo_in: TodoCreate, owner_email: str) -> TodoResponse
      
      Crea un nuovo todo.
      
      .. note::
         - complete è sempre False alla creazione
         - owner_email è estratto dal JWT (security)

   .. py:method:: update(todo_id: int, todo_in: TodoUpdate, owner_email: str) -> TodoResponse
      
      Aggiorna un todo esistente (PATCH-like).
      
      .. note::
         - Aggiorna solo i campi forniti (exclude_unset=True)
         - Blocca il cambio di owner_email (security)

   .. py:method:: delete(todo_id: int, owner_email: str) -> None
      
      Elimina un todo.
      
      :raises HTTPException: 404 se non trovato

Routers Module
==============

.. py:module:: app.routers.v1.endpoints

Todo Router
-----------

.. py:data:: router

   Router per gestione todo.
   
   Equivalente Spring: ``@RestController``
   
   Prefix: ``/api/v1/todos``

   .. py:function:: get_all_todos()
      :method: GET /api/v1/todos
      
      Lista tutti i todo dell'utente corrente.
      
      :return: List[TodoResponse]

   .. py:function:: get_todo(todo_id: int)
      :method: GET /api/v1/todos/{todo_id}
      
      Ottiene un todo specifico per ID.
      
      :return: TodoResponse
      :raises HTTPException: 404 se non trovato

   .. py:function:: create_todo(todo_in: TodoCreate)
      :method: POST /api/v1/todos
      
      Crea un nuovo todo.
      
      :return: TodoResponse (201 Created)

   .. py:function:: update_todo(todo_id: int, todo_in: TodoUpdate)
      :method: PUT /api/v1/todos/{todo_id}
      
      Aggiorna un todo esistente.
      
      :return: TodoResponse

   .. py:function:: delete_todo(todo_id: int)
      :method: DELETE /api/v1/todos/{todo_id}
      
      Elimina un todo.
      
      :return: 204 No Content

Health Router
-------------

.. py:data:: router

   Router per health check.
   
   Prefix: ``/api/v1/health``

   .. py:function:: health_check()
      :method: GET /api/v1/health/
      
      Verifica che l'applicazione sia in esecuzione.
      
      :return: {"status": "healthy", "statusCode": 200}

Dependencies Module
===================

.. py:module:: app.dependencies

.. py:function:: get_current_user_email() -> str

   Estrae l'email dell'utente dal token JWT.
   
   Equivalente Spring: ``@AuthenticationPrincipal``
   
   :return: Email dell'utente (claim 'sub' del JWT)
   :raises HTTPException: 401 se token invalido o missing 'sub'

.. py:function:: get_todo_service(db: Session = Depends(get_db)) -> TodoService

   Factory per TodoService con dependency injection.
   
   Equivalente Spring: ``@Autowired TodoService``
   
   :return: TodoService istanziato con TodoRepository

Main Module
===========

.. py:module:: app.main

.. py:data:: app

   Applicazione FastAPI principale.
   
   Equivalente Spring: ``@SpringBootApplication``
   
   .. py:attribute:: title
      :value: settings.APP_NAME
   
   .. py:attribute:: version
      :value: 1.0.0
   
   **Router registrati:**
   
   - ``/api/v1/todos`` (TodoRouter)
   - ``/api/v1/health`` (HealthRouter)
   
   **Endpoint:**
   
   - GET / : Health check root
