from fastapi import FastAPI
import requests

app=FastAPI()

@app.get("/dat")
def get_data(page:int=1,limit:int=5):
    url="https://jsonplaceholder.typicode.com/posts"
    
    response=requests.get(url)
    data=response.json()

    start=(page-1)*limit
    end=start + limit
    return{
        "page":page,
        "limit":limit,
        "total":len(data),
        "data":data[start:end],
    }