from sqlalchemy.orm import Session
from repositories.users_repository import UsersRepository
from schemas.users_schema import UserCreate, UserUpdate
from bcrypt import hashpw, gensalt

class UsersService:
    
    @staticmethod
    def create_user(db: Session, user_data: UserCreate):
        email = user_data.email
        existing_user = UsersRepository.get_by_email(db, email)

        if existing_user:
            raise ValueError("Já existe um usuário com este email.")
        
        password = user_data.password
        hashed_password = hashpw(password.encode('utf-8'), gensalt())

        user_data.password = hashed_password.decode('utf-8')
        return UsersRepository.create(db, user_data)

    @staticmethod
    def update_user(db: Session, user_data: UserUpdate):
        existing_user = UsersRepository.get_by_id(db, user_data.id)

        if not existing_user:
            raise ValueError("Usuário não encontrado.")

        return UsersRepository.update_by_id(db, user_data)
    
    @staticmethod
    def delete_user(db: Session, user_id: str):
        success = UsersRepository.delete_by_id(db, user_id)

        if not success:
            raise ValueError("Usuário não encontrado.")

        return success

    @staticmethod
    def get_all_users(db: Session):
        return UsersRepository.get_all(db)
    
    @staticmethod
    def get_user_by_id(db: Session, user_id: str):
        user = UsersRepository.get_by_id(db, user_id)

        if not user:
            raise ValueError("Usuário não encontrado.")

        return user