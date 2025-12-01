from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker
from sqlalchemy import select, delete, or_
from sqlalchemy.orm import selectinload
from fastapi import HTTPException

from app.models.groupes import Groupe
from app.models.table_association import UserGroupe
from app.models.taches import Taches

from app.schemas.groupe import GroupCreate, UserGroupAdd, UserGroupRemove, TaskAssign


class GroupeServices:

    @staticmethod
    async def create_group(Session: async_sessionmaker[AsyncSession], data: GroupCreate) -> Groupe:
        async with Session() as session:
            async with session.begin():
                group = Groupe(nom=data.nom, creator_id=data.creator_id)
                session.add(group)
            await session.refresh(group)
            return group

    @staticmethod
    async def list_groups(Session: async_sessionmaker[AsyncSession], user_id: int):
        async with Session() as session:
            stmt = (
            select(Groupe)
            # on charge directement les relations liées
            .options(
                selectinload(Groupe.user_groupes).selectinload(UserGroupe.user)
            )
            .where(
                or_(
                    Groupe.creator_id == user_id,
                    # condition sur la table d'association
                    Groupe.id.in_(
                        select(UserGroupe.group_id).where(UserGroupe.user_id == user_id)
                    )
                )
            )
        )
        result = await session.execute(stmt)
        return result.scalars().all()
        
    @staticmethod
    async def get_detail_groupe(groupe_id:int, Session: async_sessionmaker[AsyncSession]):
        async with Session() as session:
            res = await session.execute(select(Groupe).where(Groupe.id == groupe_id))
            group = res.scalar_one_or_none()
            if not group:
                raise HTTPException(status_code=404, detail="Group not found")
            return group
        
    @staticmethod
    async def get_users_of_groupe(groupe_id:int, Session: async_sessionmaker[AsyncSession]):
        async with Session() as session:
            res = await session.execute(select(Groupe).options(
                selectinload(Groupe.user_groupes).selectinload(UserGroupe.user)
            ).where(Groupe.id == groupe_id))

            group = res.scalar_one_or_none()

            if not group:
                raise HTTPException(status_code=404, detail="Group not found")
            
            response = {"members": [{"nom": el.user.username, "id": el.user.id} for el in group.user_groupes]}
            response["creator_id"] = group.creator_id
            
        return response

    @staticmethod
    async def add_user_to_group(Session: async_sessionmaker[AsyncSession], data: UserGroupAdd) -> UserGroupe:
        async with Session() as session:
            async with session.begin():
                membership = UserGroupe(
                    user_id=data.user_id,
                    group_id=data.group_id,
                    role=data.role or "member"
                )
                session.add(membership)
            await session.refresh(membership)
            return membership

    @staticmethod
    async def remove_user_from_group(Session: async_sessionmaker[AsyncSession], data: UserGroupRemove):
        async with Session.begin() as session:
            stmt = await session.execute(select(UserGroupe).where(
                UserGroupe.group_id == data.group_id,
                UserGroupe.user_id == data.user_id
            ))
            result = stmt.scalar_one_or_none()

            if not result:
                raise HTTPException(status_code=404, detail="Membership not found")

            result = await session.execute(delete(UserGroupe).where(
                UserGroupe.group_id == data.group_id,
                UserGroupe.user_id == data.user_id
            ))

        return result

    @staticmethod
    async def assign_task_to_group(Session: async_sessionmaker[AsyncSession], data: TaskAssign) -> Taches | None:
        async with Session() as session:
            async with session.begin():
                result = await session.execute(select(Taches).where(Taches.id == data.task_id))
                task = result.scalar_one_or_none()
                if not task:
                    return None
                task.groupe_id = data.group_id

            return task

    @staticmethod
    async def list_group_tasks(Session: async_sessionmaker[AsyncSession], group_id: int):
        async with Session() as session:
            result = await session.execute(select(Taches).where(Taches.groupe_id == group_id))

        return result.scalars().all()
