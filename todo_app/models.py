
from pydantic import BaseModel


class ItemCreate(BaseModel):
    title: str
    description: str | None = None
    completed: bool = False


class ItemResponse(BaseModel):
    id: int
    title: str
    description: str | None
    completed: bool
