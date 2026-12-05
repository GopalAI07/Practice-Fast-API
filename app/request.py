from fastapi import FastAPI,HTTPException
import requests

app =FastAPI()

#GET ALL data
@app.get("/posts")
def get_post():
    url="https://jsonplaceholder.typicode.com/posts"
    response=requests.get(url)
    return response.json()

@app.get("/posts/{posts_id}")
def get_posts_id(posts_id:int):
    url=f"https://jsonplaceholder.typicode.com/posts/{posts_id}"
    response=requests.get(url)
    
    if response.status_code != 200:
        raise HTTPException(status_code=404,detail="Page Not Found")
    
    return response.json()