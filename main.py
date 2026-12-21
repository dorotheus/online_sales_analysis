import random

from cart import Cart
from product import Product
from product_manager import ProductManager

manager = ProductManager()

manager.add_product(Product("Laptop", 95000, 5))
manager.add_product(Product("Mouse", 1500, 40))
manager.add_product(Product("Keyboard", 4500, 20))
manager.add_product(Product("Monitor", 28000, 8))
manager.add_product(Product("Headphones", 6000, 15))

print("Available products:")
manager.display_products()
print(f"Total inventory value: {manager.total_inventory_value():.2f} RSD")

cart = Cart()
for product in random.sample(manager.products, 3):
    cart.add_product(product)

print("\nCart contents:")
cart.display_cart()
print(f"Total to pay: {cart.total_price():.2f} RSD")
