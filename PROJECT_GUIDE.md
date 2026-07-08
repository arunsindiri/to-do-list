# Project Guide: To-Do App with Flask, PostgreSQL, and Docker

This document records the full setup, commands, workflow, and useful notes for this project from the beginning to the current state.

## 1. Project overview

This is a simple to-do app built with:
- Flask for the web application
- PostgreSQL for data storage
- Docker and Docker Compose for containerized development
- HTML, CSS, and JavaScript for the frontend

The app runs at:
- http://localhost:5000

## 2. Key files in this project

- [app.py](app.py) — Flask backend and database connection logic
- [docker-compose.yml](docker-compose.yml) — Docker services for PostgreSQL and the web app
- [Dockerfile](Dockerfile) — image build instructions for the Flask app
- [requirements.txt](requirements.txt) — Python dependencies
- [templates/index.html](templates/index.html) — frontend page
- [static/app.js](static/app.js) — frontend JavaScript for add, delete, and completion actions

## 3. What you need installed

On Windows, make sure you have:
- Python 3.11 or newer
- Docker Desktop installed and running
- PowerShell

## 4. First-time setup commands

Run these commands from the project folder:

### 4.1 Open PowerShell in the project folder

```powershell
cd C:\render
```

### 4.2 Create a virtual environment

```powershell
python -m venv .venv
```

### 4.3 Activate the virtual environment

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

### 4.4 Install Python dependencies

```powershell
python -m pip install -r requirements.txt
```

## 5. Run the app with Docker

### 5.1 Start the PostgreSQL database container

```powershell
docker compose up -d db
```

### 5.2 Start the full stack

```powershell
docker compose up --build
```

This starts:
- the PostgreSQL database container
- the Flask web container

Then open:
- http://localhost:5000

### 5.3 Stop the stack

```powershell
docker compose down
```

## 6. Run the app locally without Docker

If you want to run only the Flask app locally:

```powershell
python app.py
```

Then open:
- http://localhost:5000

## 7. How the database works

The app is configured to use PostgreSQL through the environment variables in [docker-compose.yml](docker-compose.yml).

The database connection details are:
- Host: db (inside Docker network)
- Database: todo_db
- User: todo_user
- Password: todo_pass

The app creates the todos table automatically when it starts because [app.py](app.py) calls the initialization logic.

## 8. Commands used to inspect the database

### 8.1 Connect to PostgreSQL inside the container

```powershell
docker compose exec db psql -U todo_user -d todo_db
```

### 8.2 View all rows in the todos table

```sql
SELECT * FROM todos;
```

### 8.3 List tables

```sql
\dt
```

### 8.4 Show the table structure

```sql
\d todos
```

### 8.5 Exit PostgreSQL

```sql
\q
```

## 9. Commands used during this setup process

These are the main commands that were used:

```powershell
docker --version
docker compose version

Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1

python -m pip install -r requirements.txt

docker compose up -d db
docker compose up --build
docker compose down

docker compose exec db psql -U todo_user -d todo_db
```

## 10. Git commands used

```powershell
git status --short --branch
git remote -v
git branch --show-current
git log --oneline -1
git push origin main
```

## 11. What the app currently supports

The current app supports:
- Adding todos
- Marking todos as complete or incomplete using the checkbox
- Deleting todos

It does not currently include:
- Search
- Sorting
- Editing an existing task title

## 12. Important notes

- The Docker Compose file currently includes a version line. Docker warns that it is obsolete, but the stack still works.
- The PostgreSQL data is stored in a Docker volume, so it persists between container restarts unless the volume is removed.
- The app uses the Flask development server, which is fine for local development but not for production.

## 13. Summary

To run the app from scratch:

```powershell
cd C:\render
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
docker compose up --build
```

Then open:
- http://localhost:5000

To stop it:

```powershell
docker compose down
```
