from data_store import DEFAULT_MESSAGE, product_items, find_item, get_item_identity

#Function to show all product categories

def show_categories():
    if not product_items:
            print("No Products is available.")
            return
    
    categories = {
        item["category"]
        for item in product_items
            if item.get("category")
    }
    print("\n=========================== PRODUCT CATEGORIES ===========================")

    for categorie in sorted(categories):
            print("-", categorie) 