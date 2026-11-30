# Ticket & Order Management Backend (DRF + PostgreSQL + Docker)

A backend service built with Django REST Framework, PostgreSQL, and Docker.

## Key Engineering Features
- **Layered Architecture:** Separation of concerns using a dedicated Service Layer (`services.py`), thin views, and validated serializers.
- **Authentication & Error Handling:** Stateless JWT authentication (`SimpleJWT`) with a unified custom exception handler (`401`, `403`, `409`).
- **Database Optimization:** Eliminated `N+1` query bottlenecks using `select_related`.
- **Concurrency & Data Integrity:** Atomic transactions (`transaction.atomic`), row-level locking (`select_for_update`) to prevent negative stock, database-level idempotency keys (`IntegrityError` handling), and safe post-commit hooks (`transaction.on_commit`).
- **Pagination, Filtering & Caching:** Paginated endpoints with status/search filtering and versioned per-user cache invalidation.
- **Containerization & Testing:** Containerized with Docker Compose (`web` + `PostgreSQL 16`) and covered by automated tests.

## Quick Start (Docker)
```bash
docker compose up --build