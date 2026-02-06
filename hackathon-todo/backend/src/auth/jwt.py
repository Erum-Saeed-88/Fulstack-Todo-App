from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from jose import JWTError, jwt
from typing import Optional
import os
from sqlmodel import Session as SQLModelSession
from ..models.user import User
from ..services.auth_service import get_current_user_from_token

security = HTTPBearer()

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    session: SQLModelSession = Depends(lambda: None)  # This will be injected by dependency
) -> User:
    token = credentials.credentials
    try:
        payload = jwt.decode(
            token,
            os.getenv("BETTER_AUTH_SECRET", "your-default-secret-key-change-in-production"),
            algorithms=[os.getenv("JWT_ALGORITHM", "HS256")]
        )
        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials",
                headers={"WWW-Authenticate": "Bearer"},
            )
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Assuming session is provided by dependency injection elsewhere
    # This is a simplified version - in practice, you'd inject the session properly
    return User(id=user_id, email="placeholder@example.com", name="Placeholder")  # Placeholder - actual implementation would fetch from DB