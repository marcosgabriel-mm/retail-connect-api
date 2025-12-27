from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

class Database:
    def __init__(self, db_url: str):
        try:
            self.engine = create_engine(
                db_url,
                pool_pre_ping=True,
                echo=False 
            )
            self.SessionLocal = sessionmaker(
                autocommit=False,
                autoflush=False,
                bind=self.engine
            )
        except Exception as e:
            raise ConnectionError(f"Falha ao conectar ao banco de dados: {e}")
    
    def create_tables(self):
        try:
            Base.metadata.create_all(bind=self.engine)
            print("\t  Tabelas criadas com sucesso no banco de dados.")
        except Exception as e:
            raise RuntimeError(f"\t  Falha ao criar tabelas no banco de dados: {e}")
    
    def get_engine(self):
        return self.engine
    
    def get_session(self):
        return self.SessionLocal()

def get_db():
    from app import db
    session = db.get_session()
    try:
        yield session
    finally:
        session.close()