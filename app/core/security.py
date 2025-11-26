import bcrypt, jwt, datetime, json
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from app.core.config import setting
from app.models.auth import User
from app.db.session import init_session


get_token = OAuth2PasswordBearer(tokenUrl="auth/login")

def hashpassword(password:str) -> str:
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    return hashed.decode()

def check_password(hashed:str, password:str) -> bool:
    check_in = bcrypt.checkpw(password.encode(), hashed.encode())
    return check_in

def create_token(user:User) -> str:
    payload:dict = {
        "iat": datetime.datetime.now(),
        "sub": json.dumps({"id": user.id, "username": user.username}),
        "exp": datetime.datetime.now() + datetime.timedelta(weeks=1)
    }
    token = jwt.encode(payload, key=setting.KEY, algorithm="HS256")
    return token

def decoded_token(token: str) -> dict:
    decoded = jwt.decode(token, key=setting.KEY, algorithms="HS256")
    return decoded

async def get_current_user(token:str = Depends(get_token), session:async_sessionmaker[AsyncSession] = Depends(init_session)):
    try:
        decoded = decoded_token(token).get("sub")
        if not decoded:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Accès non autorisé")
    except:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Accès non autorisé")

    current_user = json.loads(decoded)
    async with session.begin() as sess:
        user_brut = await sess.execute(select(User).where(User.id == current_user["id"]))
        user = user_brut.scalars().first()
        if not user:
            raise HTTPException(status_code=404, detail="Aucun utilisateur trouvé")
    return user
