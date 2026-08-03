from fastapi import HTTPException, Header
from supabase_client import supabase


def get_current_user(authorization: str = Header(default=None)):
    """Reusable guard: verifies the bearer token against Supabase.
    Raises 401 if missing, malformed, or invalid. Returns the user
    if valid — FastAPI injects this into any route that depends on it."""
    if not authorization or not authorization.startswith("Bearer ") or len(authorization) <= len("Bearer "):
        raise HTTPException(status_code=401, detail="Access token required")

    token = authorization.removeprefix("Bearer ").strip()

    try:
        result = supabase.auth.get_user(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    if result is None or result.user is None:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    return result.user