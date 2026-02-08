from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from Core.setup import Base


class PropertyType(Base):
    __tablename__ = 'PropertyTypes'
    Id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=False)
    Type: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
