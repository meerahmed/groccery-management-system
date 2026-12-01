from data_store import product_items,find_item,get_item_identity, DEFAULT_MESSAGE

# FUNCTION: Search for a product item by ID

def search_item():
    product_id = input("Enter Product ID to search: ").strip()
    itemFound = find_item(product_id)
    
    
    # if itemFound is None:
    #     print(DEFAULT_MESSAGE)
    #     return

    item = get_item_identity(itemFound)
    print(f"item: {itemFound}")
    print("\n------ Product Item Found ----------")
    print(f"Product ID: {item[0]}")
    print(f"Product Name: {item[1]}")  
    print(f"Product Category: {item[2]}")
    print(f"Product Price: {item[3]}")
    print(f"Product Discount Price: {item[4]}")
    print(f"Product Quantity: {item[5]}")

