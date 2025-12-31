from pydantic import BaseModel
from typing import Optional

class TodoUpdate(BaseModel):
    title:Optional[str]=None
    completed:Optional[bool]=None

class TodoCreate(BaseModel):
    title:str

class TodoResponse(BaseModel):
    id:int
    title:str
    completed:bool

    class Config:
        from_attributes=True