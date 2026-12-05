from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app=FastAPI()

#Allowed Origins[Fornt-end URL]
origins=[
    "http://localhost:3000" #forntend server url
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins ,# allowed forntend
    allow_credentials=True,
    allow_methods=["*"], #allowed all HTTP Method
    allow_headers=["*"]
)

@app.get("/")
def home():
    return{
        "message":"CORS Enable"
    }