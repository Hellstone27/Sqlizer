from typing import Optional

from Business.Mappers.schemaToDtoMapper import mapProperties, mapProperty
from Repo.propertyRepository import PropertyRepository
from Business.Models.propertyResponseDto import PropertyResponseDto


class PropertyService:
    def __init__(self, propertyRepo: PropertyRepository):
        self.propertyRepo = propertyRepo

    async def getPropertyDetailById(self, propertyId: int) -> Optional[PropertyResponseDto]:
        """
        Get property details by ID and return as DTO
        Returns None if property not found
        """
        propertySchema = await self.propertyRepo.getPropertyDetailByIdAsync(propertyId)
        if not propertySchema: return None
        return mapProperty(propertySchema)
        # Map schema to DTO

    async def getAllProperties(self) -> Optional[list[PropertyResponseDto]]:
        """
        Get all properties and return as list of DTOs
        Returns None if no properties found
        """
        propertySchemas = await self.propertyRepo.getAllPropertiesAsync()
        if not propertySchemas: return None
        return mapProperties(propertySchemas)
