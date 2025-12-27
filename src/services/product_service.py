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
    
    @staticmethod
    def update_product(db: Session, product_data: ProductUpdate):
        product = ProductRepository.get_product_by_id(db, product_data.id)

        if not product:
            raise ValueError("Produto não encontrado.")
        
        if product_data.sku:
            existing_sku = ProductRepository.get_product_by_sku(db, product_data.sku)
            if existing_sku and existing_sku.id != product_data.id:
                raise ValueError("Já existe um produto com este SKU.")
        
        return ProductRepository.update_product_by_id(db, product_data)

    @staticmethod
    def delete_product(db: Session, product_id: str):
        product = ProductRepository.get_product_by_id(db, product_id)

        if not product:
            raise ValueError("Produto não encontrado.")
        
        ProductRepository.delete_product_by_id(db, product_id)

    @staticmethod
    def get_all(db: Session):
        return ProductRepository.get_all_products(db)
    
    @staticmethod
    def get_by_id(db: Session, product_id: str):
        product = ProductRepository.get_product_by_id(db, product_id)

        if not product:
            raise ValueError("Produto não encontrado.")
        
        return product