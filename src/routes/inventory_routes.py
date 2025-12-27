from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db

from services.inventory_service import InventoryService
from schemas.inventory_schema import InventoryCreate, InventoryResponse, InventoryUpdate

router = APIRouter(prefix="/inventory", tags=["Inventário"])

@router.post("/", response_model=InventoryResponse)
async def create_inventory_item(inventory_data: InventoryCreate, db: AsyncSession = Depends(get_db)):
    try:
        return InventoryService.create_inventory_item(db=db, inventory_data=inventory_data)
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.patch("/", response_model=InventoryResponse)
async def update_inventory_item(inventory_update: InventoryUpdate, db: AsyncSession = Depends(get_db)):
    try:
        return InventoryService.update_inventory_item(db=db, update_data=inventory_update)
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.delete("/{inventory_id}", response_model=dict)
async def delete_inventory_item(inventory_id: str, db: AsyncSession = Depends(get_db)):
    try:
        InventoryService.delete_inventory_item(db=db, inventory_id=inventory_id)
        return {"message": "Item de inventário deletado com sucesso."}
    except ValueError as ve:
        raise HTTPException(status_code=404, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))