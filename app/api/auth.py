from fastapi import APIRouter, Depends

from app.schemas.auth import AuthBase
from app.db.session import init_session
from app.core.security import get_current_user
from app.services.auth import AuthServices

auth_router = APIRouter(prefix="/auth", tags=["Authentification"])

@auth_router.post("/register")
async def register(data:AuthBase, Session = Depends(init_session)):
    return await AuthServices.register(data, Session)

@auth_router.post("/login")
async def login(data:AuthBase, Session = Depends(init_session)):
    return await AuthServices.login(data, Session)

@auth_router.get("/me")
async def me(user = Depends(get_current_user)):
    return user
