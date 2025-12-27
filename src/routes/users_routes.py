from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from services.users_service import UsersService
from schemas.users_schema import UserResponse, UserCreate, UserUpdate

router = APIRouter(prefix="/users", tags=["Usuários"])

@router.post("/", response_model=UserResponse)
async def create_user(user_data: UserCreate, db: AsyncSession = Depends(get_db)):
    try:
        return UsersService.create_user(db=db, user_data=user_data)
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/", response_model=list[UserResponse])
async def get_all_users(db: AsyncSession = Depends(get_db)):
    try:
        return UsersService.get_all_users(db=db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.put("/", response_model=UserResponse)
async def update_user(user_data: UserUpdate, db: AsyncSession = Depends(get_db)):
    try:
        return UsersService.update_user(db=db, user_data=user_data)
    except ValueError as ve:
        raise HTTPException(status_code=404, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.patch("/", response_model=UserResponse)
async def partial_update_user(user_data: UserUpdate, db: AsyncSession = Depends(get_db)):
    try:
        return UsersService.update_user(db=db, user_data=user_data)
    except ValueError as ve:
        raise HTTPException(status_code=404, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/{user_id}", response_model=dict)
async def delete_user(user_id: str, db: AsyncSession = Depends(get_db)):
    try:
        UsersService.delete_user(db=db, user_id=user_id)
        return {"message": "Usuário deletado com sucesso."}
    except ValueError as ve:
        raise HTTPException(status_code=404, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))