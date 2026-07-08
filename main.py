from pydantic import BaseModel
from fastapi import FastAPI

app = FastAPI()

class User(BaseModel):
    name: str 
    age: int 
    email:str
    
@app.post("/users")
def create_user(user : User):
     return user
    


class Products(BaseModel):
    name: str
    price: float
    in_stock: bool
    
@app.post("/products")
def create_product(product : Products):
    return product


class Books(BaseModel):
    title:str
    pages:int
    is_available:bool
    
@app.post("/books")
def create_book(book : Books):
    return book

 
class Orders(BaseModel):
    item_name: str
    quantity: int
    is_paid: bool
    
@app.post("/orders")
def create_order(order:Orders):
    return order

