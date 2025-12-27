from sqlalchemy.orm import Session
from repositories.product_repository import ProductRepository
from schemas.product_schema import ProductCreate, ProductUpdate

class ProductService:

    @staticmethod
    def create_product(db: Session, product_data: ProductCreate):
        
        existing_sku = ProductRepository.get_product_by_sku(db, product_data.sku)

        if existing_sku:
            raise ValueError("Já existe um produto com este SKU.")
        
        return ProductRepository.create_product(db, product_data)