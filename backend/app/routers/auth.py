from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.dependencies import get_current_user
from app.models.user import User
from app.schemas.auth import Token, UserCreate, UserLogin, UserOut
from app.services.auth_service import login_user, register_user

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register")
def register(payload: UserCreate, db: Session = Depends(get_db)):
    user, token = register_user(db, payload)
    return {"user": UserOut.model_validate(user), "token": Token(access_token=token)}


@router.post("/login")
def login(payload: UserLogin, db: Session = Depends(get_db)):
    user, token = login_user(db, payload)
    return {"user": UserOut.model_validate(user), "token": Token(access_token=token)}


@router.get("/me", response_model=UserOut)
def me(current_user: User = Depends(get_current_user)):
    return current_user

