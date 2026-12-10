from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import session,engine
import database_models
from sqlalchemy.orm import Session


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_methods=["*"],
    allow_headers=["*"]
)

database_models.Base.metadata.create_all(bind = engine )




@app.get("/")
def greet():
    return ("hi this is my api ")\

products =  [
    Product(id = 1, name = "phone", description = "budget", price = 99, quantity = 1),
    Product(id = 2, name = "phone", description = "budget", price = 99, quantity = 1),
    Product(id = 3, name = "phone", description = "budget", price = 99, quantity = 1),
    Product(id = 4, name = "phone", description = "budget", price = 99, quantity = 1),
]

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = session()
    try:
        if db.query(database_models.Product).count() == 0:
            for product in products:
                db.add(database_models.Product(**product.model_dump()))
            db.commit()
    finally:
        db.close()

init_db()

@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    #db connection 
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/products/{id}")
def get_product_by_id(id : int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    # for product in products:
    #     if product.id == id:
    #         return products[id -1]
    # return ("product not found")
    if db_product:
        return db_product
    return "product not found"

@app.post("/products")
def add_product(product: Product,db: Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product
    # products.append(product)
    # return product

@app.put("/products/{id}")
def update(id : int , product: Product, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id ).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return "product updated "
    else:
        return "no such product "
    # for i in range(len(products)):
    #     if products[0].id == id :
    #         products[i] = product
    #         return ("Product added successfully")
    # return ("no such product found ")

@app.delete("/products/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id ).first()
    if db_product:
        db.delete(db_product)
        db.commit()
    else :
        return "no such product found "
    # for i in range(len(products)):
    #     if products[i].id == id :
    #         del products[i]
    #         return ("product delited sucessfully ")
    # return("no such product found")