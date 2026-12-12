from fastapi import Depends, FastAPI
from models import Product
from database import SessionLocal,engine
import database_models
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
)

database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "Hello, welcome to the Zyntri"

products = [
    Product(id=1, name="iphone 18", description="Latest iphone model", price=999.99, quantity=10),
    Product(id=2, name="Samsung Galaxy S21", description="Flagship Samsung phone", price=799.99, quantity=15),
    Product(id=3, name="Google Pixel 6", description="Google's latest smartphone", price=699.99, quantity=20),
    Product(id=4, name="OnePlus 9", description="High-performance OnePlus phone", price=729.99, quantity=12)
    
]

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = SessionLocal()
    try:
        count = db.query(database_models.Product).count()
        if count == 0:
            for product in products:
                db.add(database_models.Product(**product.model_dump()))
            db.commit()
    finally:
        db.close()
init_db()
    

@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()

    return db_products

@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    db_products = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_products:
        return db_products
    return {"error": "Product not found"}

@app.post("/products")
def add_product(product: Product,db: Session = Depends(get_db)):

    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{id}")
def update_product(id: int, updated_product: Product, db: Session = Depends(get_db)):
    db_products = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_products:
        db_products.name = updated_product.name
        db_products.description = updated_product.description
        db_products.price = updated_product.price
        db_products.quantity = updated_product.quantity
        db.commit()
        return "Product updated successfully"
    return {"error": "Product not found"}

@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_products = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_products:
        db.delete(db_products)
        db.commit()
        return {"message": "Product deleted"}
    return {"error": "Product not found"}