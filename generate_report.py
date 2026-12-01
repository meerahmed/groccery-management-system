from data_store import product_items, find_item,get_item_identity, DEFAULT_MESSAGE

# FUNCTION: Generate a report of all product items
def generate_report():
    if not product_items:
        print("No product records available.")
        return
    categories = {
        item["category"]
        for item in product_items
        if item.get("category")
    }

    totalPrice = sum(item.get("price", 0) for item in product_items)
    totalQuantity = sum(item.get("quantity", 0) for item in product_items)
    maxProductPrice = max(item.get("price",0) for item in product_items)



    print("\n=========================== PRODUCT REPORT ===========================")        
        
    print(
        f"\nTotal Product: {len(product_items)} "
        f"\n Total Category: {len(categories)}  {categories} "
        f"\n Total Product Price: {totalPrice} "
        f"\n Total Product Quantity: {totalQuantity} "
        f"\n Max Product Price: {maxProductPrice}"

    )