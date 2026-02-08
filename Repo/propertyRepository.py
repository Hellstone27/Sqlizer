from typing import Optional

from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import async_sessionmaker

from Repo.Schemas.Property import Property


class PropertyRepository:
    def __init__(self, dbSessionMaker: async_sessionmaker):
        self.dbSessionMaker: async_sessionmaker = dbSessionMaker

    async def getPropertyDetailByIdAsync(self, propertyId: int) -> Optional[Property]:
        """
        Fetch property details by property ID and return with all relationships loaded
        """
        query = select(Property).options(
            selectinload(Property.PropertyPics),
            selectinload(Property.Features),
            selectinload(Property.Currency),
            selectinload(Property.Country),
            selectinload(Property.State),
            selectinload(Property.City),
            selectinload(Property.Town),
            selectinload(Property.Orientation),
            selectinload(Property.DealType),
            selectinload(Property.PropertyType),
            selectinload(Property.Dealer)
        ).where(Property.Id == propertyId)
        
        async with self.dbSessionMaker() as session:
            result = await session.execute(query)

        return result.scalars().first()

    async def getAllPropertiesAsync(self) -> Optional[list[Property]]:
        """
        Fetch all properties from the database with all relationships loaded
        """
        query = select(Property).options(
            selectinload(Property.PropertyPics),
            selectinload(Property.Features),
            selectinload(Property.Currency),
            selectinload(Property.Country),
            selectinload(Property.State),
            selectinload(Property.City),
            selectinload(Property.Town),
            selectinload(Property.Orientation),
            selectinload(Property.DealType),
            selectinload(Property.PropertyType),
            selectinload(Property.Dealer)
        )
        
        async with self.dbSessionMaker() as session:
            result = await session.execute(query)

        return list(result.scalars().all())
