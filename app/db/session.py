from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine, AsyncSession


from app.core.config import setting

engine = create_async_engine(url=setting.DATABASE_URL, echo=False)

Session = async_sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)

def init_session():
    yield Session
