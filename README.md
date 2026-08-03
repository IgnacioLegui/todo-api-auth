# Task API — Auth

A CRUD API to manage a to-do list, now with real user authentication via **Supabase Auth**. 
Sign up, log in, log out, and access protected routes using a JWT bearer token.

## Setup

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
4. Create a free project at [supabase.com](https://supabase.com), then copy your **Project URL** 
   and **anon/publishable key** from Project Settings → API Keys.
5. Copy `.env.example` to `.env` and fill in your own values:
```
   cp .env.example .env
```
6. In your Supabase dashboard, go to Authentication → Sign In / Providers → Email, and turn off 
   "Confirm email" (so test signups can log in immediately).

## Run

```
uvicorn main:app --reload
```
Open `http://localhost:8000/docs` to explore the API.

## API Reference

| Method | Path | Auth required | Description |
|---|---|---|---|
| POST | /auth/signup | No | Create a new user account |
| POST | /auth/login | No | Log in, returns access + refresh tokens |
| POST | /auth/logout | **Yes** | End the current session |
| GET | /public/info | No | Open, public data |
| GET | /protected/profile | **Yes** | Returns the logged-in user's info |
| GET | /protected/dashboard | **Yes** | A second protected route, same guard |
| GET | /tasks | No | List all tasks |
| GET | /tasks/{id} | No | Get a single task |
| POST | /tasks | No | Create a task |
| PUT | /tasks/{id} | No | Update a task |
| DELETE | /tasks/{id} | No | Delete a task |

To call a protected route: log in via `/auth/login`, copy the `access_token`, then either send it 
as `Authorization: Bearer <token>`, or click **Authorize** in Swagger UI (`/docs`) and paste the 
token there once.

## Architecture note

Authentication is handled entirely by Supabase — this app never stores or hashes a password. 
`auth_guard.py` holds a single reusable `get_current_user` dependency, verified against Supabase 
on every request to a protected route, and applied to any route that needs it via 
`Depends(get_current_user)`.

## Swagger UI

![Swagger UI with bearer auth](screenshots/swagger-auth.png)