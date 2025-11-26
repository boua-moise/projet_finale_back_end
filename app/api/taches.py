from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import async_sessionmaker, AsyncSession

from app.schemas.taches import TaskCreate, TaskOut, TaskUpdate
from app.services.taches import TaskServices
from app.core.security import get_current_user
from app.db.session import init_session

taches_router = APIRouter(prefix="/tasks", tags=["Tâches"], dependencies=[Depends(get_current_user)])



# 1️⃣ Création d’une tâche
@taches_router.post("/", response_model=TaskOut)
async def create_task_endpoint(payload: TaskCreate, Session: async_sessionmaker[AsyncSession] = Depends(init_session)):
    task = await TaskServices.create_task(Session, payload)
    return task

# 2️⃣ Liste des tâches
@taches_router.get("/", response_model=list[TaskOut])
async def list_tasks_endpoint(user = Depends(get_current_user), Session: async_sessionmaker[AsyncSession] = Depends(init_session)):
    return await TaskServices.list_tasks(Session, user.id)

# 3️⃣ Modification d’une tâche
@taches_router.put("/", response_model=TaskOut)
async def update_task_endpoint(payload: TaskUpdate, Session: async_sessionmaker[AsyncSession] = Depends(init_session)):
    task = await TaskServices.update_task(Session, payload)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

# 4️⃣ Suppression d’une tâche
@taches_router.delete("/{task_id}")
async def delete_task_endpoint(task_id: int, Session: async_sessionmaker[AsyncSession] = Depends(init_session)):
    ok = await TaskServices.delete_task(Session, task_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"deleted": True}

@taches_router.put("/{task_id}")
async def checked_task_endpoint(task_id: int, Session: async_sessionmaker[AsyncSession] = Depends(init_session)):
    ok = await TaskServices.check_task(Session, task_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"checked": True}

@taches_router.put("/remove/{task_id}")
async def remove_task_from_groups_endpoint(task_id: int, Session: async_sessionmaker[AsyncSession] = Depends(init_session)):
    ok = await TaskServices.disocy_task(Session, task_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"checked": True}
