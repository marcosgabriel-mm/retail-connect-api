from pydantic import BaseModel
from uuid import UUID

class UserBase(BaseModel):
    name: str
    email: str

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: UUID

class UserUpdate(BaseModel):
    id: UUID
    name: str | None = None
    email: str | None = None

    class Config:
        from_attributes = True