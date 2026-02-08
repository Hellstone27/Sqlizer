from sqlalchemy import ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column

from Core.setup import Base


class FeatureMapping(Base):
    __tablename__ = 'FeatureMappings'
    FeatureId: Mapped[int] = mapped_column(Integer, ForeignKey("Features.Id"), primary_key=True, nullable=False)
    PropertyId: Mapped[int] = mapped_column(Integer, ForeignKey("Properties.Id"), primary_key=True, nullable=False)
