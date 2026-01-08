from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from  models import product
from database import session, engine
import database_models
from sqlalchemy.orm import Session

app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_methods=["*"],
    allow_origins=["http://localhost:3000"]
    

)

database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "project"

products=[
    product(id=1,name="phone",description="iphon12",price=2000000,quantity="10"),
    product(id=2,name="phone",description="iphon14",price=1000000,quantity="6"),
    product(id=3,name="phone",description="iphon16",price=4000000,quantity="8")
]

def get_db():
    db=session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db=session()
    count=db.query(database_models.product).count

    if count==0:
        for product in products:
            db.add(database_models.product(**product.model_dump()))
    
        db.commit()

init_db()

@app.get("/products")
def getallproducts(db: Session=Depends(get_db)):
    db_products=db.query(database_models.product).all()
    return db_products

@app.get("/products/{id}")
def getbyid(id: int ,db: Session=Depends(get_db)):
    db_product=db.query(database_models.product).filter(database_models.product.id==id).first()
    if db_product():
        return product
    return "product not found"

@app.post("/products")
def add(product:product,db: Session=Depends(get_db)):
    db.add(database_models.product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{id}")
def updateproduct(id:int,product:product,db: Session=Depends(get_db)):
    db_product=db.query(database_models.product).filter(database_models.product.id==id).first()
    if db_product:
        db_product.name=product.name
        db.commit()
        return "product "
    else:
        return "product not found"

@app.delete("/products/{id}")
def deleteproduct(id:int,db: Session=Depends(get_db)):
    db_product=db.query(database_models.product).filter(database_models.product.id==id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
    else:
        return "not deleted"