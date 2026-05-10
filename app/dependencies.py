from fastapi import Header, HTTPException
from .session import SessionState, sessions


def get_session(session_key: str = Header(..., alias="session-key")) -> SessionState:
    """Validate the session-key header and return the caller's SessionState."""
    if session_key not in sessions:
        raise HTTPException(status_code=401, detail="Invalid or expired session key")
    return sessions[session_key]
