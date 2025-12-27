from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID

class ProductBase(BaseModel):
    sku: str = Field(..., min_length=1, max_length=50)
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    selling_price: float = Field(..., gt=0)
    costing_price: float = Field(..., gt=0)
    brand: Optional[str] = None
    weight: Optional[float] = None

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    id: UUID
    sku: Optional[str] = Field(None, min_length=1, max_length=50)
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = None
    selling_price: Optional[float] = Field(None, gt=0)
    costing_price: Optional[float] = Field(None, gt=0)
    brand: Optional[str] = None
    weight: Optional[float] = None

class ProductResponse(ProductBase):
    id: UUID

    class Config:
        from_attributes = True