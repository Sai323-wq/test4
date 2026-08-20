from .models import Product
class ProductStore:
    def __init__(self):
        self.products = [
            Product(id=1, name="Keyboard", price=80, stock=12),
            Product(id=2, name="Mouse", price=35, stock=25),
            Product(id=3, name="Monitor", price=240, stock=5)]
        self.next_id = 4
    def all(self): return list(self.products)
    def get(self, product_id): return next((p for p in self.products if p.id == product_id), None)
    def create(self, product):
        item = Product(id=self.next_id, **product.model_dump())
        self.products.append(item); self.next_id += 1; return item
    def update(self, product_id, changes):
        item = self.get(product_id)
        if item is None: return None
        for key, value in changes.model_dump(exclude_none=True).items(): setattr(item, key, value)
        return item
    def delete(self, product_id):
        item = self.get(product_id)
        if item is None: return False
        self.products.remove(item); return True
