from pydantic import BaseModel
from typing import Optional
from datetime import datetime

# --- Création ---
class TaskCreate(BaseModel):
    titre: str
    deadline: Optional[datetime] = None
    owner_id: int

# --- Modification ---
class TaskUpdate(BaseModel):
    id: int
    titre: Optional[str] = None
    description: Optional[str] = None
    status: Optional[bool] = None
    deadline: Optional[datetime] = None

# --- Sortie ---
class TaskOut(BaseModel):
    id: int
    titre: str
    status: bool
    deadline: Optional[datetime]
    owner: int

    class Config:
        from_attributes = True
