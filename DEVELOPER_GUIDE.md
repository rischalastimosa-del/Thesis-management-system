

## 🧑‍💻 Developer Guide: Thesis Management System Microservices

This developer guide is based on the provided file structure and code for the Thesis Management System Microservices architecture.

## 1. System Overview

The Thesis Management System uses a microservices architecture implemented with **Flask** and orchestrated by a central **API Gateway**. Communication between services and the frontend client is routed through the gateway.

### Core Technologies

*   **Backend Framework:** Flask
*   **Database:** SQLite (per-service) with Flask-SQLAlchemy
*   **Service Communication:** HTTP via `requests`
*   **Authentication:** JWT (managed by `auth-service` and validated via `shared/auth/jwt_utils.py`)
*   **Environment:** Python Virtual Environments (`venv`) and `.env` for configuration

## 2. Repository Structure & Navigation

### 2.1. Root Folder Structure

| Directory/File | Purpose | Key Files |
| :--- | :--- | :--- |
| **`api-gateway/`** | The central entry point for all requests. Handles CORS, request forwarding, and load balancing (implicitly via direct port mapping). | `app.py` (Gateway logic) |
| **`services/<service-name>/`** | Contains all the microservices. Each service is independent, managing its own business logic and database. | `app.py` (Service logic) |
| **`shared/auth/`** | For common logic that can be imported across services, such as utility functions for handling JWTs. | `jwt_utils.py` (JWT decoder/role checker) |
| **Root** | Contains environment and build files. | `Makefile`, `setup.sh`, `setup.ps1`, `.gitignore`, `.env` |

### 2.2. Generalized Per-Service Structure

Every microservice within the `services/` directory is structured to separate concerns (e.g., Auth, Document, Group, etc.):

| Directory/File | Purpose | Development Standard |
| :--- | :--- | :--- |
| **`app.py`** | **Service Entry Point.** | Initializes the Flask app, configures the database (e.g., SQLAlchemy), and imports route handlers. Defines service constants like `SERVICE_NAME` and `PORT`. |
| **`config.py`** | **Configuration.** | Stores service-specific, non-secret constants (e.g., default limits, feature flags). **Do not** put environment secrets here. |
| **`models/`** | **Database Models.** | Contains SQLAlchemy ORM classes (`db.Model`) defining the structure of the service's database tables. |
| **`routes/`** | **API Endpoints (Controllers).** | Defines all Flask `@app.route` handlers. Responsible for request parsing, validation/security checks, and calling business logic. |
| **`services/`** | **Business Logic Layer.** | Holds complex business logic and integrations (e.g., external API calls, complex data processing). Keeps `routes/` files clean. |
| **`database/`** | Database storage. | Contains the local SQLite database files (e.g., `auth.db`). |
| **`requirements.txt`** | Dependencies. | Lists all Python packages required for this specific service. |

## 3. Getting Started

### 3.1. Setup (Dependencies & Environment)

The `Makefile` simplifies the initial setup process.

1.  **Run Setup:** Execute the `setup` target. This will create a Python virtual environment (`venv`), install dependencies for all services from their respective `requirements.txt` files, and create a default `.env` file if one does not exist.

    ```bash
    make setup
    ```

2.  **Configure Environment:** Check and populate the `.env` file, which manages all service URLs and ports.

    *   **Crucial Variables:** `GATEWAY_PORT`, `AUTH_PORT`, `GROUP_PORT`, etc.
    *   **URL Construction:** The API Gateway dynamically constructs service URLs using the port variables.

    ```bash
    # Example .env structure (Ports default to 5000-5006)
    AUTH_PORT=5001
    AUTH_SERVICE_URL=http://127.0.0.1:5001
    # ... ensure all other service ports/URLs are defined ...
    JWT_SECRET_KEY=super-secret-key-for-jwt
    ```

3.  **Activate Virtual Environment:** You must activate the environment before running any `make` or Python command.

    | Platform | Command |
    | :--- | :--- |
    | **Linux / macOS** | `source venv/bin/activate` |
    | **Windows (PowerShell)** | `.\venv\Scripts\Activate.ps1` |

### 3.2. Running and Testing the System

1.  **Start All Services:**
    ```bash
    make run
    ```
    *   **Note:** Press **`Ctrl+C`** to gracefully stop all running processes.

2.  **Test a Route:** Access any service route through the API Gateway, using the service's prefix.

    *   **Rule:** `http://127.0.0.1:5000/<SERVICE-PREFIX>/<INTERNAL-ROUTE>`

    ```bash
    # Example: Testing the status endpoint of the Auth Service
    curl -X GET http://127.0.0.1:5000/auth/status
    
    # Example: Testing a new Document Service route (assuming it's /new-doc)
    curl -X POST http://127.0.0.1:5000/document-service/new-doc
    ```

## 4. Coding Standards & Development Guidelines

### 4.1. API Gateway Routing Standard

**Key Principle: The API Gateway Strips the Service Prefix**

This is the most critical standard. The API Gateway removes the service's URL prefix (e.g., `/auth`, `/document-service`) before forwarding the request.

**Rule for Defining Routes in Microservices (`routes/` or `app.py`):**

*   **DO:** Define all service routes using the **stripped path**.
    *   **Correct (in `auth-service/app.py`):** `@app.route('/login', methods=['POST'])`
    *   **Incorrect:** `@app.route('/auth/login', methods=['POST'])`

### 4.2. Security and JWT Utilities

All protected routes **MUST** implement JWT validation using the shared module: `shared/auth/jwt_utils.py`.

*   **Purpose of `jwt_utils`:**
    *   **`decode_jwt(token)`:** Decrypts the token payload using the shared secret key from `.env`.
    *   **`has_role(payload, required_roles)`:** Performs Role-Based Access Control (RBAC) by checking if the user's role in the payload matches a required role.

*   **Example Implementation (in a Service Route Handler):**

    ```python
    from flask import request, jsonify
    from shared.auth.jwt_utils import decode_jwt, has_role
    
    @app.route('/documents', methods=['POST'])
    def create_document():
        # 1. Extract Token
        auth_header = request.headers.get('Authorization', '')
        if not auth_header.startswith('Bearer '):
            return jsonify({"msg": "Authorization header missing or invalid"}), 401
        
        token = auth_header.split(' ')[1]
        
        # 2. Decode/Validate Token (401 if invalid/expired)
        payload = decode_jwt(token)
        if "msg" in payload:
            return jsonify(payload), 401 
        
        # 3. RBAC Check (403 if unauthorized role)
        REQUIRED_ROLES = ["Student", "Faculty"]
        if not has_role(payload, REQUIRED_ROLES):
            return jsonify({"msg": "Permission denied"}), 403
    
        # 4. Proceed with Business Logic
        user_id = payload.get('user_id')
        # ... logic to save document using user_id ...
        
        return jsonify({"msg": f"Document creation approved for user {user_id}"}), 201
    ```

### 4.3. Database and Model Management

*   **`models/` folder:** Place your SQLAlchemy ORM class definitions here (e.g., `User` in Auth Service, `Document` in Document Service). These are the blueprints for your database tables.
*   **Database Configuration:** The `app.py` file must contain the logic to set up the robust file path to the local SQLite database using `os.path.join` and the `SQLALCHEMY_DATABASE_URI` configuration.
*   **Initialization:** Ensure `db.create_all()` is called within `app.app_context()` during startup to create all necessary tables.