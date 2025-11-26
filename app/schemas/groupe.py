from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

# --- Groupe ---
class GroupBase(BaseModel):
    nom: str

class GroupCreate(GroupBase):
    creator_id: int

class GroupOut(GroupBase):
    id: int
    creator_id: int
    created_at: datetime

    class Config:
        from_attributes = True

# --- Utilisateur dans un groupe ---
class UserGroupAdd(BaseModel):
    group_id: int
    user_id: int
    role: Optional[str] = "member"

class UserGroupRemove(BaseModel):
    group_id: int
    user_id: int

# --- Tâches dans un groupe ---
class TaskAssign(BaseModel):
    group_id: int
    task_id: int
