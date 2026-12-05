class Item():
    def __init__(self, name: str, price: int, quantity: int = 1):
        self.name = name
        self.price = price
        self.quantity = quantity


class Shopping_List():
    def __init__(self):
        self.list = ["ett", "två", "three"]
    
    def add_item(self, item:str) -> None:
        self.list.append(item)