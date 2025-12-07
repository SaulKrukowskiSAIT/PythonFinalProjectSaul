from product import Product

class Inventory:
    def __init__(self):
        self.products = []
    
    def load_from_file(self, filename):
        try:
            with open(filename, 'r') as file:
                for line in file:
                    line = line.strip()
                    if line:
                        parts = line.split(',')
                        if len(parts) == 4:
                            product_id = parts[0].strip()
                            name = parts[1].strip()
                            quantity = int(parts[2].strip())
                            price = float(parts[3].strip())
                            product = Product(product_id, name, quantity, price)
                            self.products.append(product)
        except FileNotFoundError:
            print(f"File {filename} not found. Starting with empty inventory.")
    
    def save_to_file(self, filename):
        with open(filename, 'w') as file:
            for product in self.products:
                file.write(f"{product.product_id},{product.name},{product.quantity},{product.price}\n")
    
    def add_product(self, product):
        self.products.append(product)
    
    def find_product(self, product_id):
        for product in self.products:
            if product.product_id == product_id:
                return product
        return None
    
    def sell_product(self, product_id, amount):
        product = self.find_product(product_id)
        if product is None:
            return None
        return product.sell(amount)
    
    def restock_product(self, product_id, amount):
        product = self.find_product(product_id)
        if product is None:
            return False
        product.restock(amount)
        return True
    
    def print_all_products(self):
        if not self.products:
            print("No products in inventory.")
        else:
            for product in self.products:
                print(product)