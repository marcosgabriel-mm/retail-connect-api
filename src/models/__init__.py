from database import Base

# Importa todos os models
from models.users_model import Users
from models.store_model import Store
from models.product_model import Product
from models.inventory_model import Inventory

# Exporta para facilitar imports
__all__ = ["Base", "Users", "Store", "Product", "Inventory"]