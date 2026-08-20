from pydantic import BaseModel, Field
class Product(BaseModel):
    id: int
    name: str
    price: float
    stock: int
class ProductCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    price: float = Field(gt=0)
    stock: int = Field(ge=0)
class ProductUpdate(BaseModel):
    name: str | None = None
    price: float | None = None
    stock: int | None = None
