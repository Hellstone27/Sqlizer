from typing import List
from sqlalchemy import String, ForeignKey, Numeric, Float, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from Core.setup import Base
from Repo.Schemas import Feature
from Repo.Schemas.PropertyPic import PropertyPic


class Property(Base):
    __tablename__ = 'Properties'

    Id: Mapped[int] = mapped_column(primary_key=True)
    Name: Mapped[str] = mapped_column(String, nullable=False)
    Description: Mapped[str] = mapped_column(String, nullable=False)
    Rooms: Mapped[int] = mapped_column(nullable=False)
    Bathrooms: Mapped[int] = mapped_column(nullable=False)
    Price: Mapped[float] = mapped_column(Float, nullable=False)
    # Age: Mapped[int] = mapped_column(Integer, nullable=False) -- todo
    CurrencyId: Mapped[int] = mapped_column(ForeignKey("Currencies.Id"), nullable=False)
    Currency: Mapped["Currency"] = relationship()
    Address: Mapped[str] = mapped_column(String, nullable=False)
    ZipCode: Mapped[str] = mapped_column(String, nullable=False)
    Latitude: Mapped[float] = mapped_column(Numeric(9, 6), nullable=False)
    Longitude: Mapped[float] = mapped_column(Numeric(9, 6), nullable=False)
    CountryId: Mapped[int] = mapped_column(ForeignKey("Countries.Id"), nullable=False)
    Country: Mapped["Country"] = relationship()
    StateId: Mapped[int] = mapped_column(ForeignKey("States.Id"), nullable=False)
    State: Mapped["State"] = relationship()
    CityId: Mapped[int] = mapped_column(ForeignKey("Cities.Id"), nullable=False)
    City: Mapped["City"] = relationship()
    TownId: Mapped[int] = mapped_column(ForeignKey("Towns.Id"), nullable=False)
    Town: Mapped["Town"] = relationship()
    OrientationId: Mapped[int] = mapped_column(ForeignKey("Orientations.Id"), nullable=False)
    Orientation: Mapped["Orientation"] = relationship()
    DealTypeId: Mapped[int] = mapped_column(ForeignKey("DealTypes.Id"), nullable=False)
    DealType: Mapped["DealType"] = relationship()
    PropertyTypeId: Mapped[int] = mapped_column(ForeignKey("PropertyTypes.Id"), nullable=False)
    PropertyType: Mapped["PropertyType"] = relationship()
    DealerId: Mapped[int] = mapped_column(ForeignKey("Dealers.Id"), nullable=False)
    Dealer: Mapped["Dealer"] = relationship()
    PropertyPics: Mapped[List["PropertyPic"]] = relationship()
    Features: Mapped[List["Feature"]] = relationship("Feature", secondary="FeatureMappings")
    Views: Mapped[int] = mapped_column(default=0)
    Discount: Mapped[int] = mapped_column(default=0)
