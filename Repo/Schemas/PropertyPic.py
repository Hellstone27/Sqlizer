from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from Core.setup import Base


class PropertyPic(Base):
    __tablename__ = 'PropertyPics'
    Id: Mapped[int] = mapped_column(primary_key=True)
    Url: Mapped[str] = mapped_column(String, nullable=False)
    PropertyId: Mapped[int] = mapped_column(ForeignKey("Properties.Id"))
