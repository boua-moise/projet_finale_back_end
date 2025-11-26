from sqlalchemy.ext.asyncio import async_sessionmaker, AsyncSession
from sqlalchemy.future import select
from fastapi import HTTPException

from app.models.auth import User
from app.schemas.auth import AuthBase

from app.core.security import hashpassword, check_password, create_token

class AuthServices:

    @staticmethod
    async def register(data:AuthBase, Session:async_sessionmaker[AsyncSession]):
        async with Session.begin() as session:
            resul_user = await session.execute(select(User).where(User.username == data.username))
            user = resul_user.scalar_one_or_none()

            if user:
                raise HTTPException(status_code=409, detail="Cet Utilisateur existe déja")
            
            session.add(User(username=data.username, password=hashpassword(data.password)))
        
        return {"response": "Utilisateur créer avec succèes"}
    
    @staticmethod
    async def login(data:AuthBase, Session:async_sessionmaker[AsyncSession]):
        async with Session.begin() as session:
            resul_user = await session.execute(select(User).where(User.username == data.username))
            user = resul_user.scalar_one_or_none()

            if not user:
                raise HTTPException(status_code=404, detail="Cet Utilisateur n'existe pas")
            
            if not check_password(user.password, data.password):
                raise HTTPException(status_code=401, detail="Accès interdit")
            
            token = create_token(user=user)

        return {"response": token}
