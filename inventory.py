# a product inventory system for a small store. It will display the full inventory in a formatted table. It will calculate the total value of the inventory. It will let the user look up a product and see its details (using .get()). It will let the user update the quantity of a product, and also use a set to track which products are in low stock.
inventory = {
    "Apples": {"price": 1.25, "quantity": 50},
    "Bananas": {"price": 0.75, "quantity": 30},
    "Oranges": {"price": 0.90, "quantity": 25},
    "Grapes": {"price": 2.15, "quantity": 45}
}
low_stock = set()

# Check for low stock items
for product, details in inventory.items():
    if details["quantity"] < 25:
        low_stock.add(product)
        print(f"Low stock: {product}")

# Display the inventory
print("Current Inventory:")
for product, details in inventory.items():
    print(f" - {product}: ${details['price']:.2f} (Quantity: {details['quantity']})")

# Display low stock items
print("Low Stock Items:")
for product in low_stock:
    print(f" - {product}")

# Calculate the total value of the inventory
total_inventory_value = sum(item["price"] * item["quantity"] for item in inventory.values())
print(f"Total Inventory Value: ${total_inventory_value:.2f}")

# Look up a product
product_name = input("Enter the name of the product you want to look up: ")
product = inventory.get(product_name)
if product:
    print(f"Product: {product_name}")
    print(f"Price: ${product['price']:.2f}")
    print(f"Quantity: {product['quantity']}")
else:
    print("Product not found.")

# Update the quantity of a product
product_name = input("Enter the name of the product you want to update: ")
if product_name in inventory:
    new_quantity = int(input("Enter the new quantity: "))
    inventory[product_name]["quantity"] = new_quantity
    print(f"Updated quantity for {product_name}: {new_quantity}")
else:
    print("Product not found.")

# Check for low stock items after the update
low_stock.clear()
for product, details in inventory.items():
    if details["quantity"] < 10:
        low_stock.add(product)

# Display the updated low stock items and display new total value
print("Updated Low Stock Items:")
for product in low_stock:
    print(f" - {product}")

total_inventory_value = sum(item["price"] * item["quantity"] for item in inventory.values())
print(f"Total Inventory Value: ${total_inventory_value:.2f}")