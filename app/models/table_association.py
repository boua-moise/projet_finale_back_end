
from sqlalchemy import Column, Integer, String, ForeignKey, Table, DateTime
from sqlalchemy.orm import mapped_column, relationship
from datetime import datetime

from app.db.base import Base

class UserGroupe(Base):
    __tablename__ = "UserGroupe"

    user_id = mapped_column(Integer, ForeignKey("User.id"), primary_key=True)
    group_id = mapped_column(Integer, ForeignKey("Groupe.id"), primary_key=True)

    role = mapped_column(String, default="member")
    joined_at = mapped_column(DateTime, default=datetime.now())

    user = relationship("User", back_populates="user_groupes")
    groupe = relationship("Groupe", back_populates="user_groupes")

    created_at = mapped_column(DateTime, default=datetime.now())
    updated_at = mapped_column(DateTime, default=datetime.now(), onupdate=datetime.now())
