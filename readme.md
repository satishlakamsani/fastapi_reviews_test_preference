# FastAPI Application: Preferences and Reviews API

This project is a clean, asynchronous FastAPI application implementing customer preferences and reviews functionality. It follows best practices for API development, database modeling, validation, and testing.

---

## Table of Contents

- [Overview](#overview)
- [Project Structure](#project-structure)
- [Key Features](#key-features)
- [Prerequisites](#prerequisites)
- [Setup and Installation](#setup-and-installation)
- [Configuration](#configuration)
- [Starting the Application](#starting-the-application)
- [Testing](#testing)
- [Technologies Used](#technologies-used)
- [Contributing Guidelines](#contributing-guidelines)
---

## Overview

This FastAPI application provides a robust API backend supporting:

- CRUD operations on customer preferences (e.g., save, don’t save, right to forget)
- Review submission and management
- Asynchronous database operations using SQLAlchemy ORM
- Input validation via Pydantic models
- Modular design for maintainability and scalability
- Comprehensive unit testing with full coverage of endpoints and database mocking

The project is suitable for scalable, production-grade API development.

---

## Project Structure

fastapi_app/
├── app/
│ ├── init.py
│ ├── main.py # FastAPI app instantiation and startup
│ ├── routes.py # API route definitions for preferences & reviews
│ ├── models.py # SQLAlchemy ORM models
│ ├── schemas.py # Pydantic models for request/response data
│ ├── database.py # Async database engine & session management
│
├── tests/
│ ├── init.py
│ ├── conftest.py # Pytest fixtures for DB setup and testing clients
│ ├── test_preferences.py # Unit tests for preferences endpoints
│ ├── test_reviews.py # Unit tests for reviews endpoints
│ ├── tests_mock.py # Isolated mock tests excluding DB dependency
│
├── requirements.txt # Fixed package dependencies
├── pytest.ini # Pytest configurations (warnings, output formatting)



---

## Key Features

- **Asynchronous FastAPI Endpoints:** High-performance handling of simultaneous requests.
- **Database Layer:** Uses SQLAlchemy models with async support connected to an RDBMS.
- **Data Validation:** Request and response payloads are validated against Pydantic schemas to ensure data integrity.
- **Routing:** Clear separation of route logic for preferences and reviews.
- **Testing:** Pytest-based tests with fixtures for reliable integration testing and mocks for unit testing.
- **Configuration:** Easily adaptable database and environment configuration.

---

## Prerequisites

- Python 3.9+
- An SQL database supported by SQLAlchemy (e.g., PostgreSQL, SQLite, MySQL)
- Git (for cloning the repository)
- Virtual environment tool (recommended)

---

## Setup and Installation

1. Clone the repository:

git clone https://github.com/your-username/fastapi_app.git
cd fastapi_app


2. Create and activate the virtual environment:

python -m venv .venv
source .venv/bin/activate # Linux/macOS
..venv\Scripts\activate # Windows


3. Install dependencies:

pip install -r requirements.txt


4. Configure your database connection details in `app/database.py` or using environment variables.

---

## Configuration

- Define your database URL (e.g., PostgreSQL, SQLite) in `app/database.py` or via environment variables.
- Example environment variable setup for Linux/macOS:

export DATABASE_URL="postgresql+asyncpg://user:password@localhost/dbname"


- Windows PowerShell:

setx DATABASE_URL "postgresql+asyncpg://user:password@localhost/dbname"


Make sure your database is accessible and configured prior to application startup.

---

## Starting the Application

Run the FastAPI app locally with automatic reload for development:

uvicorn app.main:app --reload


The API will be available at:

http://127.0.0.1:8000


---

## Testing

To run all unit and integration tests with detailed output:

pytest -v


- Tests rely on temporary test databases set up via fixtures found in `tests/conftest.py`.
- Mock tests simulate database behavior to isolate application logic.

---

## Technologies Used

- **FastAPI:** Modern, fast ASGI web framework for Python
- **SQLAlchemy:** ORM for database modeling with async capabilities
- **Pydantic:** Data parsing and validation library
- **Uvicorn:** Lightweight ASGI server for serving the FastAPI app
- **Pytest:** Testing framework with support for fixtures and mocking

---

## Contributing Guidelines

Contributions and issue reports are welcome. Please submit via GitHub:

- Fork the repository
- Create a feature branch
- Submit pull requests with descriptive commit messages
- Ensure tests pass and coverage is maintained

---


