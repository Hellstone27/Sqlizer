from typing import List

from sqlalchemy import Integer, String, ForeignKey
from sqlalchemy.orm import Mapped, relationship, mapped_column

from Core.setup import Base
from Repo.Schemas.City import City


class State(Base):
    __tablename__ = 'States'
    Id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=False)
    Name: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    CountryId: Mapped[int] = mapped_column(ForeignKey("Countries.Id"), nullable=False)
    Cities: Mapped[List["City"]] = relationship("City")
