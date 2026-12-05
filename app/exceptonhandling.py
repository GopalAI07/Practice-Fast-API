from fastapi import FastAPI, status, HTTPException,requests
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app= FastAPI()

class UserNotFoundException(Exception):
   def __init__(self, name:str):
      self.name=name

@app.exception_handler(UserNotFoundException)
def user_not_found_handler(request:requests, exc:UserNotFoundException):
   return JSONResponse(
      status_code=404,
      content={
         "status":"error",
         "message":f"User {exc.name} not found"
      }
   )
   
   
@app.get("/user/{name}")
def get_user(name):
   
   if name != "mohit":
      raise UserNotFoundException(name)
   return {
      "name":name,
   }
