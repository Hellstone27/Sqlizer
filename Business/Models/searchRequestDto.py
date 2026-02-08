from pydantic import BaseModel


class SearchRequestDto(BaseModel):
    userQuery: str
