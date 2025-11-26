from sqlalchemy import ForeignKey, String, DateTime, Integer
from sqlalchemy.orm import mapped_column, relationship
from datetime import datetime

from app.db.base import Base

class User(Base):
    __tablename__ = "User"

    id = mapped_column(Integer, primary_key=True, autoincrement=True, index=True)
    username = mapped_column(String, unique=True)
    password = mapped_column(String)

    # Relation vers UserGroupe
    user_groupes = relationship("UserGroupe", back_populates="user")

    taches = relationship("Taches", back_populates="user")

    created_at = mapped_column(DateTime, default=datetime.now())
    updated_at = mapped_column(DateTime, default=datetime.now(), onupdate=datetime.now())
