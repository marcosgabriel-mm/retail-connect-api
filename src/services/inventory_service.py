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