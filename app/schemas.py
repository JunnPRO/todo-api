"""Request and response shapes."""
from pydantic import BaseModel, Field


class TodoCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)


class Todo(BaseModel):
    id: int
    title: str
    done: bool = False
