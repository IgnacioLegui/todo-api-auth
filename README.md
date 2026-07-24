# Task API — SQLite

A CRUD API to manage a to-do list, built with FastAPI. This is the sequel to the 
in-memory version: storage now lives in a SQLite file (`tasks.db`) instead of a 
Python list, so data survives a server restart.

## Why SQLite

SQLite needs no separate server or install — the entire database is one file 
(`tasks.db`), created automatically the first time the app runs. For a small project 
like this, it gives real persistence with zero setup, which is exactly what a Python 
list in memory couldn't do.

## How to run

1. Clone this repo and enter the folder
2. Create and activate a virtual environment:
```
   python -m venv venv
   venv\Scripts\activate
```
3. Install dependencies:
```
   pip install -r requirements.txt
```
4. Start the server:
```
   uvicorn main:app --reload
```
5. Open `http://localhost:8000/docs` to explore the API

`tasks.db` is created automatically on first run, seeded with 3 example tasks. The 
file is git-ignored, so every clone starts fresh.

## Endpoints

| Method | Path | Description |
|---|---|---|
| GET | / | Basic info about the API |
| GET | /health | Health check |
| GET | /tasks | List all tasks |
| GET | /tasks/{id} | Get a single task |
| POST | /tasks | Create a new task |
| PUT | /tasks/{id} | Update a task |
| DELETE | /tasks/{id} | Delete a task |

## Example request

```
HTTP/1.1 200 OK
date: Fri, 24 Jul 2026 03:35:11 GMT
server: uvicorn
content-length: 150
content-type: application/json

[{"id":5,"title":"Buy milk and eggs","done":true},{"id":6,"title":"Walk the dog","done":false},{"id":7,"title":"Finish CRUD assignment","done":false}]
```

## Exploring the database by hand

Opened `tasks.db` in DB Browser for SQLite and ran a few queries directly against it. 
Example:

```sql
SELECT COUNT(*) FROM tasks;
```

Ran `SELECT COUNT(*) FROM tasks;` — returned 3, confirming the seed only ran once 
despite multiple restarts.

![DB Browser](screenshots/db-browser.png)