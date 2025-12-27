from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID
from schemas.users_schema import UserResponse

class StoreBase(BaseModel):
    name: str = Field(..., min_length=3, max_length=100)
    address: str = Field(..., min_length=5)
    phone_number: Optional[str] = None
    cnpj: str = Field(..., min_length=14, max_length=18)

class StoreCreate(StoreBase):
    manager_id: UUID

class StoreUpdate(BaseModel):
    store_id: UUID
    name: Optional[str] = Field(None, min_length=3, max_length=100)
    address: Optional[str] = Field(None, min_length=5)
    phone_number: Optional[str] = None
    manager_id: Optional[UUID] = None

class StoreResponse(StoreBase):
    id: UUID
    manager_id: Optional[UUID] = None

    class Config:
        from_attributes = True

class StoreWithManager(StoreResponse):
    manager: Optional[UserResponse] = None