from typing import List

from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, relationship, mapped_column

from Core.setup import Base
from Repo.Schemas import State


class Country(Base):
    __tablename__ = 'Countries'
    Id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=False)
    Name: Mapped[str] = mapped_column(String(500), unique=True, nullable=False)
    States: Mapped[List["State"]] = relationship("State")
