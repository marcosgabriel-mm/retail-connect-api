from sqlalchemy import Column, Integer, String, DateTime, Float, DECIMAL, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from uuid import uuid4
from database import Base

class Inventory(Base):
    __tablename__ = "inventory"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    create_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    quantity = Column(Integer, nullable=False, default=0)
    last_restock_date = Column(DateTime(timezone=True), nullable=True)
    
    store_id = Column(
        UUID(as_uuid=True),
        ForeignKey("stores.id", ondelete="CASCADE"),
        nullable=False
    )

    product_id = Column(
        UUID(as_uuid=True),
        ForeignKey("products.id", ondelete="CASCADE"),
        nullable=False
    )

    product = relationship("Product", back_populates="inventory_items")
    store = relationship("Store", back_populates="inventory_items")