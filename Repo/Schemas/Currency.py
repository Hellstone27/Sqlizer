from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from Core.setup import Base


class Currency(Base):
    __tablename__ = 'Currencies'
    Id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=False)
    Name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
