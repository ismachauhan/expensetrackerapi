from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.user_repository import get_user_by_email
from app.schemas.auth import LoginRequest
from app.utils.security import verify_password

from app.utils.jwt import create_access_token


def login_user(db: Session, login_data: LoginRequest):
    # Find the user by email
    user = get_user_by_email(db, login_data.email)

    # If user doesn't exist
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

  
    if not verify_password(login_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    access_token = create_access_token(
    {
        "sub": str(user.id)
    }
)
    return {
        "access_token": access_token,
    "token_type": "bearer"
    }