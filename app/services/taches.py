from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker
from sqlalchemy import select, delete
from fastapi import HTTPException


from app.models.taches import Taches
from app.schemas.taches import TaskCreate, TaskUpdate

class TaskServices:

    @staticmethod
    async def create_task(Session: async_sessionmaker[AsyncSession], data: TaskCreate) -> Taches:
        async with Session.begin() as session:
           
            task = Taches(
                titre=data.titre,
                deadline=data.deadline,
                owner=data.owner_id,
            )
            session.add(task)

        return task

    @staticmethod
    async def list_tasks(Session: async_sessionmaker[AsyncSession], user_id:int):
        async with Session() as session:
            result = await session.execute(select(Taches).where(Taches.owner == user_id))
            return result.scalars().all()

    @staticmethod
    async def update_task(Session: async_sessionmaker[AsyncSession], data: TaskUpdate) -> Taches | None:
        async with Session.begin() as session:
            result = await session.execute(select(Taches).where(Taches.id == data.id))
            task = result.scalar_one_or_none()
            if not task:
                return None
            if data.titre is not None:
                task.titre = data.titre
            if data.status is not None:
                task.status = data.status
            if data.deadline is not None:
                task.deadline = data.deadline
        return task

    @staticmethod
    async def check_task(Session: async_sessionmaker[AsyncSession], task_id: int) -> bool:
        async with Session.begin() as session:
            stmt = select(Taches).where(Taches.id == task_id)
            result = await session.execute(stmt)

            taks = result.scalar_one_or_none()

            if not taks:
                raise HTTPException(status_code=404, detail="Aucune taches trouvé")
            
            taks.status = True

        return True
    
    @staticmethod
    async def delete_task(Session: async_sessionmaker[AsyncSession], task_id: int) -> bool:
        async with Session.begin() as session:
            stmt = delete(Taches).where(Taches.id == task_id)
            result = await session.execute(stmt)
        return True
    
    @staticmethod
    async def disocy_task(Session: async_sessionmaker[AsyncSession], task_id: int) -> bool:
        async with Session.begin() as session:
            stmt = select(Taches).where(Taches.id == task_id)
            result = await session.execute(stmt)

            taks = result.scalar_one_or_none()

            if not taks:
                raise HTTPException(status_code=404, detail="Aucune taches trouvé")
            
            taks.groupe_id = None
        return True