from typing import List
from sqlalchemy.orm import Session

from models.users_model import Users as UsersModel
from schemas.users_schema import UserCreate, UserUpdate


class UsersRepository:
    
    @staticmethod
    def get_all(db: Session) -> List[UsersModel]:
        return db.query(UsersModel).all()
    
    @staticmethod
    def get_by_id(db: Session, user_id: str) -> UsersModel | None:
        return db.query(UsersModel).filter(UsersModel.id == user_id).first()
    
    @staticmethod
    def create(db: Session, user_data: UserCreate) -> UsersModel:
        user = UsersModel(**user_data.model_dump())
        db.add(user)
        db.commit()
        db.refresh(user)
        return user
                
    @staticmethod
    def update_by_id(db: Session, update_data: UserUpdate) -> UsersModel | None:
        user = db.query(UsersModel).filter(UsersModel.id == update_data.id).first()
        if not user:
            return None
        
        for key, value in update_data.model_dump(exclude_unset=True).items():
            setattr(user, key, value)
        
        db.commit()
        db.refresh(user)
        return user
    
    @staticmethod
    def delete_by_id(db: Session, user_id: str) -> bool:
        user = db.query(UsersModel).filter(UsersModel.id == user_id).first()
        if not user:
            return False
        
        db.delete(user)
        db.commit()
        return True
    
    @staticmethod
    def get_by_email(db: Session, email: str) -> UsersModel | None:
        return db.query(UsersModel).filter(UsersModel.email == email).first()