from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.schemas.users import UserCreate, UserResponse
from app.services.user_service import create_user

router = APIRouter(prefix="/api/v1/users", tags=["users"])

@router.get("/")
def get_users():
    return {"users": ["User1", "User2"]}

@router.post("/", response_model=UserResponse)
def create_new_user(user: UserCreate, db: Session = Depends(get_db)):
    create_user(db, user)
    return UserResponse(username=user.username)