from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from Core.setup import Base


class Orientation(Base):
    __tablename__ = 'Orientations'
    Id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=False)
    Name: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
