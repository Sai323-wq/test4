from app.service import ProductService
from app.store import ProductStore
def test_search_is_case_insensitive():
    assert [p.id for p in ProductService(ProductStore()).search("KEYBOARD")]==[1]
def test_empty_search_returns_all():
    assert len(ProductService(ProductStore()).search(""))==3
def test_inventory_value():
    assert ProductService(ProductStore()).inventory_value()==(80*12)+(35*25)+(240*5)
