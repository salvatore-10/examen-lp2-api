from fastapi import APIRouter, Depends
from auth import get_current_user
from models import User
from schemas import UserInfo

router = APIRouter()

@router.get("/credenciales", response_model=UserInfo)
def credenciales(current_user: User = Depends(get_current_user)):
    return {"id": current_user.id, "username": current_user.username}
