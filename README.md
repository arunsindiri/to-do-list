# To-Do App

This project is a simple to-do application built with:
- HTML, CSS, and JavaScript for the frontend
- Python Flask for the backend API
- PostgreSQL for data storage
- Docker for containerized development

## Steps to run locally

1. Install Docker Desktop and ensure it is running.
2. Install Python 3.11 or newer.
3. Create and activate a virtual environment.
4. Install dependencies with `pip install -r requirements.txt`.
5. Start PostgreSQL with Docker Compose using `docker compose up -d db`.
6. Start the Flask app with `python app.py`.
7. Open http://localhost:5000 in your browser.

## Docker Compose

Run the full stack:

```bash
docker compose up --build
```
