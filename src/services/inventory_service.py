from sqlalchemy.orm import Session
from repositories.inventory_repository import InventoryRepository
from schemas.inventory_schema import InventoryCreate, InventoryUpdate

class InventoryService:
    @staticmethod
    def create_inventory_item(db: Session, inventory_data: InventoryCreate):

        already_exists = InventoryRepository.get_by_product_and_store(
            db,
            product_id=inventory_data.product_id,
            store_id=inventory_data.store_id
        )

        if already_exists:
            raise ValueError("Já existe esse produto cadastrado nessa loja.")
        
        return InventoryRepository.create_inventory_item(db, inventory_data)
    
    @staticmethod
    def update_inventory_item(db: Session, update_data: InventoryUpdate):

        existing_item = InventoryRepository.get_by_id(db, update_data.id)

        if not existing_item:
            raise ValueError("Item de inventário não encontrado.")
        
        return InventoryRepository.update_inventory_item(db, update_data)
    
    @staticmethod
    def delete_inventory_item(db: Session, inventory_id: str):
        existing_item = InventoryRepository.get_by_id(db, inventory_id)

        if not existing_item:
            raise ValueError("Item de inventário não encontrado.")
        
        return InventoryRepository.delete_inventory_item_by_id(db, inventory_id)
    
    @staticmethod
    def list_inventory_items(db: Session):
        return InventoryRepository.get_all(db)
    
    @staticmethod
    def get_inventory_item_by_id(db: Session, inventory_id: str):
        inventory_item = InventoryRepository.get_by_id(db, inventory_id)

        if not inventory_item:
            raise ValueError("Item de inventário não encontrado.")
        
        return inventory_item
    
    @staticmethod
    def get_inventory_item_by_product(db: Session, product_id: str):
        inventory_item = InventoryRepository.get_by_product(db, product_id)

        if not inventory_item:
            raise ValueError("Item de inventário não encontrado para esse produto na loja especificada.")
        
        return inventory_item

    @staticmethod
    def get_inventory_item_by_store(db: Session, store_id: str):
        inventory_items = InventoryRepository.get_by_store(db, store_id)

        if not inventory_items:
            raise ValueError("Nenhum item de inventário encontrado para essa loja.")
        
        return inventory_items