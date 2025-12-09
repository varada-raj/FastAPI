from fastapi import FastAPI, Depends
from models import Product
from fastapi.middleware.cors import CORSMiddleware
from database import session, engine
import database_models
from sqlalchemy.orm import Session

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#create all tables in the database
database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet() -> str:
    return "Welcome to Varadaraj's application"  

products = [
    Product(id=1,name="phone",description="budget phone",price=100,quantity=10),
    Product(id=2,name="laptop",description="mid range laptop",price=200,quantity=20),
    Product(id=3,name="tablet",description="budget tablet",price=300,quantity=30),
    Product(id=4,name="smartwatch",description="mid range smartwatch",price=400,quantity=40),
    Product(id=5,name="headphones",description="budget headphones",price=500,quantity=50),
    Product(id=6,name="keyboard",description="mid range keyboard",price=600,quantity=60),
    Product(id=7,name="mouse",description="budget mouse",price=700,quantity=70),
    Product(id=8,name="monitor",description="mid range monitor",price=800,quantity=80),
    Product(id=9,name="printer",description="budget printer",price=900,quantity=90),
    Product(id=10,name="scanner",description="budget scanner",price=1000,quantity=100),
]

# We create a function to create a session , with dependency injection
def get_db():
    db = session()
    try:
        yield db # yield is used to return the database session
    finally:
        db.close()
# we use this dependency injection in the function to get the database session


def init_db():
    db = session()
    # Notion for xplanation of the code:

    # count the number of products in the database
    count = db.query(database_models.Product).count()

    if count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
        db.commit() # in session we have to commit the changes to the database, also we have assigned autocommit=False in database.py
    db.close() # close the database connection

init_db()


@app.get("/products")
def get_all_products(db: Session = Depends(get_db)): # we use Depends(get_db) to get the database session
    db_products = db.query(database_models.Product).all()
    return db_products


# This is a get request to get a product by id
@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    # filter is used to filter thef data from the database
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        return db_product
    return {"error": "Product not found"}

@app.post("/products") # This is a post request to add a product to the database
def add_product(product: Product, db:Session = Depends(get_db)) -> Product:
    db_product = database_models.Product(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product


@app.put("/products/{id}") # This is a put request to update a product in the database
def update_product(id: int, product: Product, db: Session = Depends(get_db)) -> str:
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        db.refresh(db_product)
        return "Product updated successfully"
    return "Product not found"

@app.delete("/products/{id}") # This is a delete request to delete a product from the database
def delete_product(id: int, db: Session = Depends(get_db)) -> str:
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product deleted successfully"
    return "Product not found"