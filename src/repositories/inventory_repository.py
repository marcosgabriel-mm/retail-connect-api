import datetime
from typing import List
from sqlalchemy.orm import Session

from models.inventory_model import Inventory as InventoryModel
from schemas.inventory_schema import InventoryCreate, InventoryUpdate

class InventoryRepository:
    @staticmethod
    @staticmethod
    def create_inventory_item(db: Session, inventory_data: InventoryCreate) -> InventoryModel:
        inventory_dict = inventory_data.model_dump()
        
        # ✅ Define a data de restock se não foi fornecida
        if not inventory_dict.get('last_restock_date'):
            inventory_dict['last_restock_date'] = datetime.datetime.now(datetime.timezone.utc)
        
        inventory = InventoryModel(**inventory_dict)
        db.add(inventory)
        db.commit()
        db.refresh(inventory)
        return inventory
    
    @staticmethod
    def get_by_product_and_store(db: Session, product_id: str, store_id: str) -> InventoryModel | None:
        return db.query(InventoryModel).filter(
            InventoryModel.product_id == product_id,
            InventoryModel.store_id == store_id
        ).first()