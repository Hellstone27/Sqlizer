from pydantic import BaseModel


class ChatRequestDto(BaseModel):
    message: str
    threadId: str
    propertyId: int

