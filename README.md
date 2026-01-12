

# 📘 Thesis Management System: Microservices

## Microservices Architecture using Flask & SQLite

This project is a **Thesis Management System** built using a Flask-based microservices architecture. Each core functionality is implemented as an independent service running on its own port and backed by its own SQLite database. Authentication and authorization are centralized in a dedicated **Auth Service** using **JWT** and **role-based access control (RBAC)**.

---

## 🏗 Architecture Overview

| Component | Technology / Role |
| :--- | :--- |
| **Architecture Pattern** | Microservices Architecture with API Gateway |
| **Backend Framework** | Python Flask |
| **Database** | SQLite (per service) with Flask-SQLAlchemy |
| **Service Communication** | HTTP Request Forwarding (API Gateway) |
| **Authentication** | JWT (JSON Web Tokens) + RBAC |
| **Orchestration** | Unix `Makefile` |

---

## 📂 Project Structure

```
thesis-management-system/
│
├── api-gateway/            # Central entry point, handles routing & CORS (Port 5000)
│   └── app.py
├── services/
│   ├── auth-service/       # Authentication, user management, JWT issuance (Port 5001)
│   ├── group-service/      # Group & adviser management (Port 5002)
│   ├── document-service/   # Document submission & storage (Port 5003)
│   ├── evaluation-service/ # Adviser & panel evaluations (Port 5004)
│   ├── reporting-service/  # Reports & exports (Port 5005)
│   └── analytics-service/  # Analytics & trends (Port 5006)
├── shared/
│   └── auth/               # Shared utilities for JWT decoding and role checking
├── .env                    # Environment variables (Ports, URLs, Secrets)
├── Makefile                # Build/Run/Clean commands (Primary Dev Tool)
├── setup.sh                # Linux/macOS setup script (used by `make setup`)
├── setup.ps1               # Windows setup script
└── README.md
```

---

## ⚙️ System Requirements

- Python 3.9 or higher
- pip (Python package manager)
- `make` (or equivalent build tool for `Makefile` execution, typically pre-installed on Linux/macOS)

---

## 🚀 Setup Instructions (Recommended)

The entire setup process is streamlined using the `Makefile`.

### 1. Initial Setup

This command creates the `venv` (virtual environment), installs all dependencies from the respective `requirements.txt` files, and generates a default `.env` file if it doesn't exist.

```bash
make setup
```

### 2. Configure Environment

Review and update the `.env` file at the root of the project. This file is critical as the API Gateway uses the defined ports and URLs to locate each microservice.

```dotenv
# .env (Example essential configuration)
GATEWAY_PORT=5000

AUTH_PORT=5001
AUTH_SERVICE_URL=http://127.0.0.1:5001

GROUP_PORT=5002
# ... and so on for all other services
JWT_SECRET_KEY=super-secret-key-for-jwt
```

### 3. Activate Virtual Environment

You must activate the environment before running the services.

| Platform | Command |
| :--- | :--- |
| **Linux / macOS** | `source venv/bin/activate` |
| **Windows (CMD)** | `venv\Scripts\activate` |
| **Windows (PowerShell)** | `.\venv\Scripts\Activate.ps1` |

---

## ▶ Running the Services

Use the `make run` command to start all microservices and the API Gateway simultaneously. The `Makefile` manages all PIDs and sets up a graceful shutdown trap.

### 1. Start All

```bash
# Must be run after activating the virtual environment
make run
```
> **NOTE:** Press **`Ctrl+C`** to stop all running services gracefully.

### 2. Status & Stopping

| Command | Description |
| :--- | :--- |
| `make status` | Lists all running microservice processes (PID and command). |
| `make stop` | Forces the termination of all microservice processes. |
| `make clean` | **DANGER!** Removes the `venv` and all generated `.db` files. |

## 🌐 API Endpoint Map (Via API Gateway)

All client requests must go through the API Gateway (default: `http://127.0.0.1:5000`).

| Microservice | Gateway Prefix | Status Endpoint (Full URL) |
| :--- | :--- | :--- |
| **API Gateway** | N/A | `http://127.0.0.1:5000/gateway/status` |
| **Auth Service** | `/auth` | `http://127.0.0.1:5000/auth/status` |
| **Group Service** | `/group-service` | `http://127.0.0.1:5000/group-service/status` |
| **Document Service** | `/document-service` | `http://127.0.0.1:5000/document-service/status` |
| **Evaluation Service** | `/evaluation-service` | `http://127.0.0.1:5000/evaluation-service/status` |
| **Reporting Service** | `/reporting-service` | `http://127.0.0.1:5000/reporting-service/status` |
| **Analytics Service** | `/analytics-service` | `http://127.0.0.1:5000/analytics-service/status` |

---

## 🧪 Development Standards & Guidelines

### 1. API Gateway Routing Principle

**The API Gateway (`api-gateway/app.py`) strips the service prefix before forwarding the request.**

*   **Client Request:** `POST /document-service/documents`
*   **Gateway Forward:** `POST http://127.0.0.1:5003/documents`

**Developer Rule:** All routes in microservice `app.py` files **must not** include the service prefix.

| **DO** (Inside a Microservice) | **DON'T** (Inside a Microservice) |
| :--- | :--- |
| `@app.route('/login')` | `@app.route('/auth/login')` |
| `@app.route('/document/<id>')` | `@app.route('/document-service/document/<id>')` |

### 2. Authentication

*   The **Auth Service** is responsible for generating and refreshing JWTs.
*   All other microservices must use the shared utility **`shared/auth/jwt_utils.py`** to decode and validate tokens and check user roles for protected endpoints.
    ```python
    # In any service/app.py
    from shared.auth.jwt_utils import decode_jwt, has_role
    # ... use in a decorator or route function
    ```

### 3. Database Management

*   Each service owns its SQLite database.
*   New models are created using `flask_sqlalchemy.SQLAlchemy` in the respective `app.py`.
*   Ensure `db.create_all()` is called within `app.app_context()` on startup to initialize new tables. Use `make clean` to delete all `.db` files for a fresh start.

---

## 👨‍🎓 Academic Notes

This project demonstrates key concepts for academic review:

- Microservices architecture and API Gateway pattern.
- Role-based access control (RBAC) via JWTs.
- Modular, independently deployable services.
- RESTful API design principles.

---

## 📄 License

This project is intended for academic use only.
