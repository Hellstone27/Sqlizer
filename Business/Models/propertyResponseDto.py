from pydantic import BaseModel

from Business.Models.dealerResponseDto import DealerResponseDto


class PropertyResponseDto(BaseModel):
    Id: int
    Name: str
    Price: float
    PropertyPics: list[str]
    Views: int
    Rooms: int
    Bathrooms: int
    Description: str
    # Age: int -- todo
    Currency: str
    Address: str
    ZipCode: str
    Latitude: float
    Longitude: float
    Country: str
    State: str
    City: str
    Town: str
    Orientation: str
    DealType: str
    PropertyType: str
    Dealer: DealerResponseDto
    Features: list[str]
    Views: int
    Discount: int
