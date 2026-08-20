class ProductService:
    def __init__(self, store): self.store = store
    def list_products(self, low_stock=False):
        products = self.store.all()
        if low_stock: return [p for p in products if p.stock <= 5]
        # INTENTIONAL BUG: zero-stock products are hidden.
        return [p for p in products if p.stock > 0]
    def search(self, query):
        q = query.strip().lower()
        if not q: return self.store.all()
        return [p for p in self.store.all() if q in p.name.lower()]
    def inventory_value(self):
        return sum(p.price * p.stock for p in self.store.all())
