from sqlalchemy import ForeignKey, String, DateTime, Integer, Boolean
from sqlalchemy.orm import mapped_column, relationship
from datetime import datetime

from app.db.base import Base

class Taches(Base):
    __tablename__ = "Taches"

    id = mapped_column(Integer, primary_key=True, autoincrement=True, index=True)
    owner = mapped_column(ForeignKey("User.id"), index=True)
    groupe_id = mapped_column(ForeignKey("Groupe.id"), nullable=True, index=True)
    titre = mapped_column(String)
    status = mapped_column(Boolean, default=False)
    deadline = mapped_column(DateTime)

    user = relationship("User", back_populates="taches")
    groupe = relationship("Groupe", back_populates="taches")

    created_at = mapped_column(DateTime, default=datetime.now())
    updated_at = mapped_column(DateTime, default=datetime.now(), onupdate=datetime.now())
