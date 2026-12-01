from data_store import product_items, find_item,get_item_identity, DEFAULT_MESSAGE

# FUNCTION: Delete a product item by ID
def delete_item():
    product_id = input("Enter Product ID to delete: ").strip()
    itemFound = find_item(product_id)
    
    if itemFound is None:
        print(DEFAULT_MESSAGE)
        return

    product_items.remove(itemFound)
    print(f"Product item deleted: {itemFound['id']}")