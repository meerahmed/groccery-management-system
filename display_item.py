#Display all product items
from data_store import product_items, get_item_identity, DEFAULT_MESSAGE
def display_items():
    if not product_items:
        print("No product records available.")
        return
    print("\n=========================== PRODUCT LIST ===========================")

    for item in product_items:
        identity = get_item_identity(item)
        #print(identity)
        print(
            f"Product ID: {identity[0]} |"
            f" Product Name: {identity[1]} |"
            f" Product Category: {identity[2]} |"
            f" Product Price: {identity[3]} |"
            f" Product Quantity: {identity[4]}"
        )
    