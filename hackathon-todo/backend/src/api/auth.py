from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from datetime import datetime, timedelta, timezone
from ..database import get_session
from ..models.user import User, UserCreate, UserRead
from ..services.auth_service import authenticate_user, create_access_token, get_password_hash
from ..auth.middleware import verify_token
from typing import Dict, Any

router = APIRouter(tags=["Authentication"])

@router.post("/auth/register")
def register(user: UserCreate, session: Session = Depends(get_session)):
    # Check if user already exists
    existing_user = session.exec(select(User).where(User.email == user.email)).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    # Create new user
    hashed_password = get_password_hash(user.password)
    db_user = User(
        name=user.name,
        email=user.email,
        password_hash=hashed_password
    )
    session.add(db_user)
    try:
        session.commit()
        session.refresh(db_user)
    except Exception as e:
        session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating user: {str(e)}"
        )

    # Create access token
    access_token_expires = timedelta(minutes=30)
    access_token = create_access_token(
        data={"sub": str(db_user.id)}, expires_delta=access_token_expires
    )

    return {"user": db_user, "token": access_token}


@router.post("/auth/login")
def login(user_credentials: Dict[str, str], session: Session = Depends(get_session)):
    email = user_credentials.get("email")
    password = user_credentials.get("password")

    user = authenticate_user(session, email, password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Update last login
    user.last_login = datetime.now(timezone.utc)
    session.add(user)
    session.commit()

    # Create access token
    access_token_expires = timedelta(minutes=30)
    access_token = create_access_token(
        data={"sub": user.id}, expires_delta=access_token_expires
    )

    return {"user": user, "token": access_token}


@router.post("/auth/logout")
def logout():
    # In a real implementation, you might want to invalidate the token
    # For now, we'll just return a success message
    return {"message": "Successfully logged out"}


@router.get("/auth/me", response_model=User)
def get_current_user(current_user: User = Depends(verify_token)):
    return current_user