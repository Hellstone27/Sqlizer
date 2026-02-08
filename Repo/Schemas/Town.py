from sqlalchemy import Integer, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from Core.setup import Base


class Town(Base):
    __tablename__ = 'Towns'
    Id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=False)
    Name: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    CityId: Mapped[int] = mapped_column(ForeignKey("Cities.Id"), nullable=False)
