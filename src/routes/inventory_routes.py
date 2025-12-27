from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db

from services.inventory_service import InventoryService
from schemas.inventory_schema import InventoryCreate, InventoryResponse

router = APIRouter(prefix="/inventory", tags=["Inventário"])

@router.post("/", response_model=InventoryResponse)
async def create_inventory_item(inventory_data: InventoryCreate, db: AsyncSession = Depends(get_db)):
    try:
        return InventoryService.create_inventory_item(db=db, inventory_data=inventory_data)
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))