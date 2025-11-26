from sqlalchemy import ForeignKey, String, DateTime, Integer
from sqlalchemy.orm import mapped_column, relationship
from datetime import datetime

from app.db.base import Base


class Groupe(Base):
    __tablename__ = "Groupe"

    id = mapped_column(Integer, primary_key=True)
    nom = mapped_column(String)
    creator_id = mapped_column(Integer, ForeignKey("User.id"))

    user_groupes = relationship("UserGroupe", back_populates="groupe")

    taches = relationship("Taches", back_populates="groupe")

    creator = relationship("User", foreign_keys=[creator_id])

    created_at = mapped_column(DateTime, default=datetime.now())
    updated_at = mapped_column(DateTime, default=datetime.now(), onupdate=datetime.now())
