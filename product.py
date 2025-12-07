class Product:
    def __init__(self, product_id, name, quantity, price):
        self.product_id = product_id
        self.name = name
        self.quantity = quantity
        self.price = price
    
    def sell(self, amount):
        if self.quantity >= amount:
            self.quantity = self.quantity - amount
            return True
        else:
            return False
    
    def restock(self, amount):
        self.quantity = self.quantity + amount
    
    def __str__(self):
        return f"{self.product_id} | {self.name} | Qty: {self.quantity} | ${self.price}"