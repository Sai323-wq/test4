from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)
def test_lists_products():
    r=client.get("/api/products"); assert r.status_code==200; assert len(r.json())==3
def test_get_product():
    r=client.get("/api/products/2"); assert r.status_code==200; assert r.json()["name"]=="Mouse"
def test_missing_product(): assert client.get("/api/products/999").status_code==404
def test_create_product():
    r=client.post("/api/products",json={"name":"USB Hub","price":25,"stock":10})
    assert r.status_code==201 and r.json()["name"]=="USB Hub"
def test_update_product():
    r=client.patch("/api/products/1",json={"stock":7}); assert r.status_code==200; assert r.json()["stock"]==7
def test_search():
    r=client.get("/api/products?q=mouse"); assert r.status_code==200; assert len(r.json())==1
def test_low_stock():
    r=client.get("/api/products?low_stock=true"); assert r.status_code==200; assert {p["id"] for p in r.json()}=={3}
def test_zero_stock_products_are_listed():
    r=client.post("/api/products",json={"name":"Out of Stock","price":10,"stock":0})
    assert r.status_code==201
    pid=r.json()["id"]
    r=client.get("/api/products")
    assert pid in {p["id"] for p in r.json()}
