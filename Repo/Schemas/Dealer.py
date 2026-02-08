from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from Core.setup import Base


class Dealer(Base):
    __tablename__ = 'Dealers'
    Id: Mapped[int] = mapped_column(Integer, primary_key=True)
    Name: Mapped[str] = mapped_column(String(500), unique=True, nullable=False, index=True)
    Address: Mapped[str] = mapped_column(String, nullable=False)
    ContactNo: Mapped[str] = mapped_column(String(15), nullable=False, unique=True)
    Email: Mapped[str] = mapped_column(String(200), nullable=False, unique=True)
    Rating: Mapped[int] = mapped_column(Integer)
