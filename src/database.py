from sqlalchemy import create_engine

class Database:
    def __init__(self, db_url: str):
        try:
            self.engine = create_engine(db_url)
        except Exception as e:
            raise ConnectionError(f"Falha ao conectar ao banco de dados: {e}")

    def get_engine(self):
        return self.engine