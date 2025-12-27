from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db

from services.product_service import ProductService
from schemas.product_schema import ProductCreate, ProductResponse, ProductUpdate

router = APIRouter(prefix="/products", tags=["Produtos"])

@router.post("/", response_model=ProductResponse)
async def create_product(product_data: ProductCreate, db: AsyncSession = Depends(get_db)):
    try:
        return ProductService.create_product(db=db, product_data=product_data)
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.patch("/", response_model=ProductResponse)
async def update_product(product_data: ProductUpdate, db: AsyncSession = Depends(get_db)):
    try:
        return ProductService.update_product(db=db, product_data=product_data)
    except ValueError as ve:
        raise HTTPException(status_code=404, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.delete("/{product_id}", response_model=dict)
async def delete_product(product_id: str, db: AsyncSession = Depends(get_db)):
    try:
        ProductService.delete_product(db=db, product_id=product_id)
        return {"message": "Produto deletado com sucesso."}
    except ValueError as ve:
        raise HTTPException(status_code=404, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/", response_model=list[ProductResponse])
async def list_products(db: AsyncSession = Depends(get_db)):
    try:
        return ProductService.get_all(db=db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(product_id: str, db: AsyncSession = Depends(get_db)):
    try:
        return ProductService.get_by_id(db=db, product_id=product_id)
    except ValueError as ve:
        raise HTTPException(status_code=404, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))