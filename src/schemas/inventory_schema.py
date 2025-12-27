from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from uuid import UUID

class InventoryBase(BaseModel):
    quantity: int = Field(..., ge=0)
    last_restock_date: Optional[datetime] = None
    store_id: UUID
    product_id: UUID

class InventoryCreate(InventoryBase):
    pass

class InventoryUpdate(BaseModel):
    id: UUID
    quantity: Optional[int] = Field(None, ge=0)
    last_restock_date: Optional[datetime] = None

class InventoryResponse(InventoryBase):
    id: UUID
    updated_at: datetime
    create_at: datetime

    class Config:
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }