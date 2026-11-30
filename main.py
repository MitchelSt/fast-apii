from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    price: float
    is_offer: bool = False


# Tijdelijke database
items = {
    1: Item(name="Laptop", price=999.99),
    2: Item(name="Mouse", price=29.99),
    3: Item(name="Keyboard", price=79.99),
}


@app.get("/")
def read_root():
    return {"Hello": "World"}


# Alle items ophalen
@app.get("/items")
def get_items():
    return items


# Eén item ophalen
@app.get("/items/{item_id}")
def get_item(item_id: int):
    return items.get(item_id, {"error": "Item not found"})


# Nieuw item toevoegen
@app.post("/items/{item_id}")
def create_item(item_id: int, item: Item):
    items[item_id] = item
    return {"message": "Item added", "item": item}


# Bestaand item aanpassen
@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    if item_id not in items:
        return {"error": "Item not found"}

    items[item_id] = item
    return {"message": "Item updated", "item": item}


# Item verwijderen
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in items:
        return {"error": "Item not found"}

    del items[item_id]
    return {"message": "Item deleted"}