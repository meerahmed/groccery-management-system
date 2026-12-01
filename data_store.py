product_items = [
    {
        "id": 1,
        "name": "Rice",
        "category": "Grains",
        "price": 50.0,
        "discount_price":45,   
        "quantity": 100
    },
    {
        "id": 2,
        "name": "Wheat",
        "category": "Grains",
        "price": 40.0,
         "discount_price":35,  
        "quantity": 150     
    },
    {
        "id": 3,
        "name": "Rice",
        "category": "Grains",
        "price": 50.0,
        "discount_price":45,
        "quantity": 100
    },
    {
        "id": 4,
        "name": "Oil",
        "category": "Cooking",
        "price": 100.0,
        "discount_price":90,
        "quantity": 50      
    },
    {
        "id": 5,
        "name": "Butter",
        "category": "Dairy",
        "price": 50.0,
        "discount_price":45,
        "quantity": 100
    },
    {
        "id": 6,
        "name": "Milk",
        "category": "Dairy",
        "price": 50.0,
        "discount_price":48,
        "quantity": 100
    },
]

DEFAULT_MESSAGE = "Product item not found. Please check the Product ID and try again."

def find_item(item_id):
    for item in product_items:
        if item['id'] == item_id:
            return item  # Debugging line
        return item
        
    return None


def get_item_identity(item):
    return (
        item["id"],
        item["name"],
        item["category"],
        item["price"],
        item["quantity"],
        item["discount_price"],
        )


