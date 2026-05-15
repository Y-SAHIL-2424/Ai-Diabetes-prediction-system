from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.activity import ActivityLog
from app.models.user import User
from app.schemas.auth import UserCreate, UserLogin
from app.utils.security import create_access_token, get_password_hash, verify_password


def register_user(db: Session, payload: UserCreate) -> tuple[User, str]:
    existing = db.query(User).filter(User.email == payload.email.lower()).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email is already registered")
    user = User(email=payload.email.lower(), full_name=payload.full_name.strip(), hashed_password=get_password_hash(payload.password))
    db.add(user)
    db.flush()
    db.add(ActivityLog(user_id=user.id, action="account_created", detail="User registered successfully"))
    db.commit()
    db.refresh(user)
    return user, create_access_token(str(user.id))


def login_user(db: Session, payload: UserLogin) -> tuple[User, str]:
    user = db.query(User).filter(User.email == payload.email.lower()).first()
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")
    db.add(ActivityLog(user_id=user.id, action="login", detail="User signed in"))
    db.commit()
    return user, create_access_token(str(user.id))

