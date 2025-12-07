from inventory import Inventory
from product import Product

def main():
    inventory = Inventory()
    filename = "inventory.csv"
    # Load existing data
    inventory.load_from_file(filename)
    
    running = True
    while running:
        print("\n--- Mini Inventory System ---")
        print("1. Add Product")
        print("2. Sell Product")
        print("3. Restock Product")
        print("4. Show All Products")
        print("5. Exit and Save")

        choice = input("Choose an option: ")
        if choice == "1":
            # Add product
            try:
                product_id = input("Enter product ID: ")
                name = input("Enter product name: ")
                quantity = int(input("Enter quantity: "))
                price = float(input("Enter price: "))
                
                product = Product(product_id, name, quantity, price)
                inventory.add_product(product)
                print(f"Product {product_id} added successfully!")
            except ValueError:
                print("Invalid input. Please enter valid numbers for quantity and price.")

        elif choice == "2":
            # Sell product
            try:
                product_id = input("Enter product ID: ")
                amount = int(input("Enter amount to sell: "))
                
                result = inventory.sell_product(product_id, amount)
                if result is None:
                    print(f"Product {product_id} not found.")
                elif result:
                    print(f"Successfully sold {amount} units of {product_id}.")
                else:
                    print(f"Insufficient quantity for product {product_id}.")
            except ValueError:
                print("Invalid input. Please enter a valid number for amount.")

        elif choice == "3":
            # Restock product
            try:
                product_id = input("Enter product ID: ")
                amount = int(input("Enter amount to restock: "))
                
                result = inventory.restock_product(product_id, amount)
                if result:
                    print(f"Successfully restocked {amount} units of {product_id}.")
                else:
                    print(f"Product {product_id} not found.")
            except ValueError:
                print("Invalid input. Please enter a valid number for amount.")

        elif choice == "4":
            # Show products
            print("\nCurrent Inventory:")
            inventory.print_all_products()

        elif choice == "5":
            # Save and exit
            inventory.save_to_file(filename)
            print("Inventory saved. Goodbye!")
            running = False

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()