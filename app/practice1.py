from fastapi import FastAPI
from pydantic import BaseModel
app= FastAPI()

# class User(BaseModel):
#     name:str
#     age:int
#     email:str

class Address(BaseModel):
    city:str
    pinecode:int

class User(BaseModel):
    name:str
    age:int
    address:Address


@app.get("/")
def home():
    return {"message":"Hello without Home page"}

@app.get("/about")
def about():
    return{"message":"this is about page"}

@app.get("/users/{user_id}")
def get_users(user_id:int):
    return {"user_id": user_id}

@app.get("/users") 
def get_users(name:str=None):
    return {"Name": name}

@app.get("/products") 
def get_products(limit:int=10):
    return {"Limit":limit}

@app.get("/items")
def get_items(name:str,price:int=0):
    return {"name":name,"price":price}
   
@app.post("/create-user")
def create_user(user:User):
    data=user
    return {
        "message":f"User Created data is ${data}",
        "data":user
        }