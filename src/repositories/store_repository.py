from typing import List
from sqlalchemy.orm import Session

from models.store_model import Store as StoreModel
from schemas.store_schema import StoreCreate, StoreUpdate

class StoreRepository:
    
    @staticmethod
    def create_store(db: Session, store_data: StoreCreate) -> StoreModel:
        store = StoreModel(**store_data.model_dump())
        db.add(store)
        db.commit()
        db.refresh(store)
        return store
    
    @staticmethod
    def update_store_by_id(db: Session, updates: StoreUpdate) -> StoreModel:
        store = db.get(StoreModel, updates.store_id)
        if not store:
            return None
        
        for key, value in updates.model_dump(exclude_unset=True).items():
            setattr(store, key, value)
        
        db.commit()
        db.refresh(store)
        return store
    
    @staticmethod
    def delete_store_by_id(db: Session, store_id: str) -> bool:
        store = db.get(StoreModel, store_id)
        if not store:
            return False
        
        db.delete(store)
        db.commit()
        return True

    @staticmethod
    def get_store_by_id(db: Session, store_id: str) -> StoreModel | None:
        return db.get(StoreModel, store_id)

    @staticmethod
    def get_all_stores(db: Session) -> List[StoreModel]:
        return db.query(StoreModel).all()
    
    @staticmethod
    def get_by_address(db: Session, address: str) -> StoreModel | None:
        return db.query(StoreModel).filter(StoreModel.address == address).first()