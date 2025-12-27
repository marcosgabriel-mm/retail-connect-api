from fastapi import FastAPI
from dotenv import load_dotenv, dotenv_values
from contextlib import asynccontextmanager

from database import Database
from models import Users, Store, Product, Inventory

from routes import users_routes
from routes import store_routes
from routes import product_routes
from routes import inventory_routes

load_dotenv()
config = dotenv_values(".env")

db = Database(db_url=str(config.get("DATABASE_URL")))

@asynccontextmanager
async def lifespan(app: FastAPI):
    db.create_tables()
    yield

app = FastAPI(title="Retail Connect API", version="1.0.0", lifespan=lifespan)

app.include_router(users_routes.router, prefix="/api/v1")
app.include_router(store_routes.router, prefix="/api/v1")
app.include_router(product_routes.router, prefix="/api/v1")
app.include_router(inventory_routes.router, prefix="/api/v1")

@app.get("/api/v1/", tags=["Root"])
async def read_root():
    return {"message": "Bem-vindo à API Retail Connect!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app, 
        host="0.0.0.0", 
        port=int(config.get("API_PORT", 8000))
    )