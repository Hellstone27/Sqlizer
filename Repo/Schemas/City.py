from typing import List

from sqlalchemy import Integer, String, ForeignKey
from sqlalchemy.orm import Mapped, relationship
from sqlalchemy.orm import mapped_column

from Core.setup import Base
from Repo.Schemas.Town import Town


class City(Base):
    __tablename__ = 'Cities'
    Id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=False)
    Name: Mapped[str] = mapped_column(String(500), unique=True, nullable=False)
    StateId: Mapped[int] = mapped_column(ForeignKey("States.Id"), nullable=False)
    Towns: Mapped[List["Town"]] = relationship("Town")
