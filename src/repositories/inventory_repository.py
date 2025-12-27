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
    def update_inventory_item(db: Session, update_data: InventoryUpdate) -> InventoryModel:
        inventory = db.get(InventoryModel, update_data.id)
        
        if update_data.quantity is not None:
            inventory.quantity = update_data.quantity
        
        if update_data.last_restock_date is not None:
            inventory.last_restock_date = update_data.last_restock_date
        
        db.commit()
        db.refresh(inventory)
        return inventory

    @staticmethod
    def get_by_product_and_store(db: Session, product_id: str, store_id: str) -> InventoryModel | None:
        return db.query(InventoryModel).filter(
            InventoryModel.product_id == product_id,
            InventoryModel.store_id == store_id
        ).first()
    
    @staticmethod
    def get_by_id(db: Session, inventory_id: str) -> InventoryModel | None:
        return db.get(InventoryModel, inventory_id)
    
    @staticmethod
    def delete_inventory_item_by_id(db: Session, inventory_id: str) -> bool:
        inventory = db.get(InventoryModel, inventory_id)
        if not inventory:
            return False
        
        db.delete(inventory)
        db.commit()
        return True
    
    @staticmethod
    def get_all(db: Session) -> List[InventoryModel]:
        return db.query(InventoryModel).all()
    
    @staticmethod
    def get_by_id(db: Session, inventory_id: str) -> InventoryModel | None:
        return db.get(InventoryModel, inventory_id)
    
    @staticmethod
    def get_by_store(db: Session, store_id: str) -> List[InventoryModel]:
        return db.query(InventoryModel).filter(
            InventoryModel.store_id == store_id
        ).all()
    
    @staticmethod
    def get_by_product(db: Session, product_id: str) -> List[InventoryModel]:
        return db.query(InventoryModel).filter(
            InventoryModel.product_id == product_id
        ).all()
        