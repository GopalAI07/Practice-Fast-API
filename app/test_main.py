from fastapi.testclient import TestClient 
from main import app

client=TestClient(app)

#Test Home API
def test_hom():
    response=client.get("/")
    #status code check
    assert response.status_code==200
    #response data check
    assert response.json()=={"message":"Hello World"}

#Test ADD API
def test_add():
    response=client.get("/add?a=5&b=3")

    assert response.status_code==200
    assert response.json() == {"result":8}