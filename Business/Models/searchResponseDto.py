from pydantic import BaseModel


class SearchResponseDto(BaseModel):
    Id: int
    Name: str
    Price: float
    PropertyPics: list[str]
    Views: int
    Discount: int
    Rooms: int
    Bathrooms: int
