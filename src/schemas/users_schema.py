from pydantic import BaseModel
from typing import Optional
from uuid import UUID

class UserBase(BaseModel):
    name: str
    email: str

class UserCreate(UserBase):
    password: str
    role: str | None = "client"  

class UserResponse(UserBase):
    id: UUID
    role: str

class UserUpdate(BaseModel):
    id: UUID
    name: Optional[str] = None
    email: Optional[str] = None

    class Config:
        from_attributes = True