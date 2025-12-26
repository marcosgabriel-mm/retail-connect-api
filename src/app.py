from fastapi import FastAPI
from dotenv import load_dotenv, dotenv_values

from database import Database

load_dotenv()
config = dotenv_values(".env")

db = Database(db_url=str(config.get("DATABASE_URL")))
app = FastAPI(title="Retail Connect API", version="1.0.0", openapi_prefix="/api/v1")

@app.get("/")
async def read_root():
    return {"message": "Bem-vindo à API Retail Connect!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app, 
        host="0.0.0.0", 
        port=int(config.get("API_PORT", 8000))
    )