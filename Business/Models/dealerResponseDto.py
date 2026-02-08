from pydantic import BaseModel


class DealerResponseDto(BaseModel):
    Id: int
    Name: str
    Address: str
    ContactNo: str
    Email: str
    Rating: int
