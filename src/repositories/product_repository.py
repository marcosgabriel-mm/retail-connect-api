from typing import List
from sqlalchemy.orm import Session

from models.product_model import Product as ProductModel
from schemas.product_schema import ProductCreate, ProductUpdate


class ProductRepository:
    
    @staticmethod
    def create_product(db: Session, product_data: ProductCreate) -> ProductModel:
        product = ProductModel(**product_data.model_dump())
        db.add(product)
        db.commit()
        db.refresh(product)
        return product
    
    @staticmethod
    def update_product_by_id(db: Session, updates: ProductUpdate) -> ProductModel:
        product = db.get(ProductModel, updates.id)
        if not product:
            return None
        
        for key, value in updates.model_dump(exclude_unset=True).items():
            setattr(product, key, value)
        
        db.commit()
        db.refresh(product)
        return product
    
    @staticmethod
    def delete_product_by_id(db: Session, product_id: str) -> bool:
        product = db.get(ProductModel, product_id)
        if not product:
            return False
        
        db.delete(product)
        db.commit()
        return True

    @staticmethod
    def get_product_by_sku(db: Session, sku: str) -> ProductModel | None:
        return db.query(ProductModel).filter(ProductModel.sku == sku).first()
    
    @staticmethod
    def get_product_by_id(db: Session, product_id: str) -> ProductModel | None:
        return db.get(ProductModel, product_id)
    
    @staticmethod
    def get_all_products(db: Session) -> List[ProductModel]:
        return db.query(ProductModel).all()