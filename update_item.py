from data_store import product_items,find_item,get_item_identity, DEFAULT_MESSAGE

# FUNCTION: Update a product item by ID
def update_item():
    product_id = input("Enter Product ID to update: ")

    itemFound = find_item(product_id)
    if itemFound is None:
        print(DEFAULT_MESSAGE)
        return

    print("\n-------Product Item Found-----------")

    product_name = input(f"Enter new Product name current value ({itemFound['name']}): ").strip()
    product_price = input(f"Enter new Product price current value ({itemFound['price']}): ").strip()
    product_discount_price = input(f"Enter new Product discount price current value ({itemFound['discount_price']}): ").strip()
    product_quantity = input(f"Enter new Product quantity current value ({itemFound['quantity']}): ").strip()

    # Update the item with new values if provided, otherwise keep the current value
    itemFound['name'] = product_name if product_name else itemFound['name']
    itemFound['price'] = float(product_price) if product_price else itemFound['price']
    itemFound['discount_price'] = float(product_discount_price) if product_discount_price else itemFound['discount_price']
    itemFound['quantity'] = int(product_quantity) if product_quantity else itemFound['quantity']    

    print("Product updated successfully!")
