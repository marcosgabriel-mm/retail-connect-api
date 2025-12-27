from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db

from services.store_service import StoreService
from schemas.store_schema import StoreCreate, StoreResponse, StoreUpdate, StoreWithManager

router = APIRouter(prefix="/stores", tags=["Lojas"])

@router.post("/", response_model=StoreResponse)
async def create_store(store_data: StoreCreate, db: AsyncSession = Depends(get_db)):
    try:
        return StoreService.create_store(db=db, store_data=store_data)
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/", response_model=list[StoreResponse])
async def get_all_stores(db: AsyncSession = Depends(get_db)):
    try:
        return StoreService.get_all_stores(db=db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/{store_id}", response_model=StoreWithManager)
async def get_store_by_id(store_id: str, db: AsyncSession = Depends(get_db)):
    try:
        return StoreService.get_store_by_id(db=db, store_id=store_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/{store_id}", response_model=dict)
async def delete_store(store_id: str, db: AsyncSession = Depends(get_db)):
    try:
        StoreService.delete_store_by_id(db=db, store_id=store_id)
        return {"message": "Loja deletada com sucesso."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.patch("/", response_model=StoreResponse)
async def update_store(store_update: StoreUpdate, db: AsyncSession = Depends(get_db)):
    try:
        return StoreService.update_store(db=db, updates=store_update)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
