# Add new product to the grocery management system
from data_store import product_items, find_item, DEFAULT_MESSAGE


def add_product():
    
    product_id = input("Enter Product ID: ").strip()
    if not product_id:
        print("Enter valid product Id Please.")
        return
    
    existing_item = find_item(product_id)
    if existing_item:
        print(f"Product item already exists: {existing_item}")
        return

    product_name = input("Enter Product Name: ").strip()
    product_category = input("Enter Product Category: ").strip()

    try:
        product_price = float(input("Enter Product Price: "))
    except ValueError:
        print("Invalid input. Please enter a valid number for Product Price.")
        return

    try:
        product_quantity = int(input("Enter Product Quantity: "))
    except ValueError:
        print("Invalid input. Please enter a valid integer for Product Quantity.")
        return

    new_product = {
        "id": product_id,
        "name": product_name,
        "category": product_category,
        "price": product_price,
        "quantity": product_quantity
    }

    product_items.append(new_product)
    print(f"Product added successfully: {new_product}")