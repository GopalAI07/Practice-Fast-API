from fastapi import FastAPI
import requests
import time

app=FastAPI()

#Cache Storage
cache_data=[]
last_fetch=0

@app.get("/data")
def get_data():
    global cache_data, last_fetch

    start = time.time()

    if time.time() - last_fetch>60:
        print("Fetching Fresh Data")
        url="https://jsonplaceholder.typicode.com/posts"
    
        response=requests.get(url)
        cache_data=response.json()
    
        last_fetch=time.time()
    else:
        print("Using cache Data")

    end=time.time()

    time_taken=round(end-start,4)

    print("Time Taken:",time_taken)

    return{
        "time_taken":time_taken,
        "data":cache_data[:5]
    }        