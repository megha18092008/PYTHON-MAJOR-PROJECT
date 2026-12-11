
# SHOPSTOCK - Online Store Inventory Lookup

# Step 1: Create inventory using nested dictionaries

inventory = {
    "P101": {"name": "Laptop", "price": 45000, "stock": 10, "category": "Electronics"},
    "P102": {"name": "Mobile", "price": 18000, "stock": 15, "category": "Electronics"},
    "P103": {"name": "Headphones", "price": 1200, "stock": 20, "category": "Accessories"},
    "P104": {"name": "Keyboard", "price": 800, "stock": 12, "category": "Accessories"},
    "P105": {"name": "Mouse", "price": 500, "stock": 25, "category": "Accessories"},
    "P106": {"name": "Monitor", "price": 12000, "stock": 8, "category": "Electronics"},
    "P107": {"name": "Printer", "price": 7000, "stock": 6, "category": "Electronics"},
    "P108": {"name": "USB Cable", "price": 250, "stock": 30, "category": "Accessories"}
}


# Step 2: Search for a product

def lookup(code):
    product = inventory.get(code)

    if product is None:
        print("Product code not found!")
    else:
        print("\nProduct Details:")
        print("Name:", product["name"])
        print("Price: Rs.", product["price"])
        print("Stock:", product["stock"])
        print("Category:", product["category"])


# Step 3: Sell a product

def sell(code, qty):
    product = inventory.get(code)

    if product is None:
        print("Invalid product code!")
    elif qty <= 0:
        print("Quantity must be greater than zero!")
    elif product["stock"] >= qty:
        product["stock"] -= qty
        print("Sale successful!")
        print("Remaining stock:", product["stock"])
    else:
        print("Not enough stock available!")


# Step 4: Restock a product

def restock(code, qty):
    product = inventory.get(code)

    if product is None:
        print("Invalid product code!")
    elif qty <= 0:
        print("Quantity must be greater than zero!")
    else:
        product["stock"] += qty
        print("Stock updated successfully!")
        print("New stock:", product["stock"])


# Step 5: Display products category-wise

def display_inventory():
    print("\n========== SHOPSTOCK INVENTORY ==========")

    for code, details in inventory.items():
        print("\nProduct Code:", code)
        print("Name:", details["name"])
        print("Price: Rs.", details["price"])
        print("Stock:", details["stock"])
        print("Category:", details["category"])


# Step 6: Show products with low stock

def low_stock(threshold):
    print("\n========== LOW STOCK PRODUCTS ==========")

    found = False

    for code, details in inventory.items():
        if details["stock"] <= threshold:
            print(code, "-", details["name"],
                  "- Stock:", details["stock"])
            found = True

    if not found:
        print("No low stock products found.")


# Step 7: Calculate total inventory value

def total_inventory_value():
    total = sum(
        details["price"] * details["stock"]
        for details in inventory.values()
    )

    print("\nTotal Inventory Value: Rs.", total)


# Step 8: Main menu

def main():
    while True:
        print("\n================================")
        print("       SHOPSTOCK SYSTEM")
        print("================================")
        print("1. Search Product")
        print("2. Sell Product")
        print("3. Restock Product")
        print("4. Display All Products")
        print("5. Show Low Stock Products")
        print("6. Calculate Inventory Value")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            code = input("Enter product code: ").upper()
            lookup(code)

        elif choice == "2":
            code = input("Enter product code: ").upper()
            try:
                qty = int(input("Enter quantity to sell: "))
                sell(code, qty)
            except ValueError:
                print("Please enter a valid number!")

        elif choice == "3":
            code = input("Enter product code: ").upper()
            try:
                qty = int(input("Enter quantity to add: "))
                restock(code, qty)
            except ValueError:
                print("Please enter a valid number!")

        elif choice == "4":
            display_inventory()

        elif choice == "5":
            try:
                threshold = int(input("Enter stock threshold: "))
                if threshold < 0:
                    print("Threshold cannot be negative!")
                else:
                    low_stock(threshold)
            except ValueError:
                print("Please enter a valid number!")

        elif choice == "6":
            total_inventory_value()

        elif choice == "7":
            print("Thank you for using ShopStock!")
            break

        else:
            print("Invalid choice! Please try again.")


# Run the program
if __name__ == "__main__":
    main()
