from sqlalchemy.orm import Session
from repositories.store_repository import StoreRepository
from schemas.store_schema import StoreCreate, StoreUpdate

from services.users_service import UsersService

class StoreService:
    
    @staticmethod
    def create_store(db: Session, store_data: StoreCreate):
        
        address = store_data.address
        existing_store = StoreRepository.get_by_address(db, address)

        if existing_store:
            raise ValueError("Já existe uma loja neste endereço.")
        
        user = UsersService.get_user_by_id(db, store_data.manager_id)
        
        if not user.role == "manager":
            raise ValueError("O usuário designado não possui a função de gerente.")

        return StoreRepository.create_store(db, store_data)

    @staticmethod
    def update_store(db: Session, updates: StoreUpdate):

        existing_store = StoreRepository.get_by_address(db, updates.address)
        if existing_store and existing_store.id != updates.store_id:
            raise ValueError("Já existe uma loja neste endereço.")

        if updates.manager_id:
            user = UsersService.get_user_by_id(db, updates.manager_id)
            if not user.role == "manager":
                raise ValueError("O usuário designado não possui a função de gerente.")

        return StoreRepository.update_store_by_id(db, updates)

    @staticmethod
    def delete_store_by_id(db: Session, store_id: str):
        result = StoreRepository.delete_store_by_id(db, store_id)

        if not result:
            raise ValueError("Loja não encontrada.")

        return result

    @staticmethod
    def get_all_stores(db: Session):
        return StoreRepository.get_all_stores(db)
    
    @staticmethod
    def get_store_by_id(db: Session, store_id: str):
        store = StoreRepository.get_store_by_id(db, store_id)
        if not store:
            raise ValueError("Loja não encontrada.")

        return store