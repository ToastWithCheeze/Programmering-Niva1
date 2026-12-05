class Item():
    def __init__(self, name: str, price: int = 1, quantity: int = 1):
        self.name = name
        self.price = price
        self.quantity = quantity
    
def item_to_dict(obj: Item):
    return{
        "name": obj.name,
        "price": obj.price,
        "quantity": obj.quantity
    }

class Shopping_List():
    def __init__(self):
        self.list = ["ett", "två", "three"]
    
    def add_item(self, name: str) -> None:
        item = Item(name)
        self.list.append(item)
        print(item_to_dict(item))