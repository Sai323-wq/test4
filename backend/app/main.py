from fastapi import FastAPI, HTTPException, Query
from .models import Product, ProductCreate, ProductUpdate
from .store import ProductStore
from .service import ProductService
app = FastAPI(title="StoreFlow API")
store = ProductStore(); service = ProductService(store)
@app.get("/api/health")
def health(): return {"status": "ok"}
@app.get("/api/products", response_model=list[Product])
def products(low_stock: bool = Query(False), q: str | None = None):
    if q is not None: return service.search(q)
    return service.list_products(low_stock)
@app.get("/api/products/{product_id}", response_model=Product)
def get_product(product_id: int):
    item = store.get(product_id)
    if item is None: raise HTTPException(404, "Product not found")
    return item
@app.post("/api/products", response_model=Product, status_code=201)
def create_product(payload: ProductCreate): return store.create(payload)
@app.patch("/api/products/{product_id}", response_model=Product)
def update_product(product_id: int, payload: ProductUpdate):
    item = store.update(product_id, payload)
    if item is None: raise HTTPException(404, "Product not found")
    return item
@app.delete("/api/products/{product_id}")
def delete_product(product_id: int):
    if not store.delete(product_id): raise HTTPException(404, "Product not found")
    return {"deleted": True}
