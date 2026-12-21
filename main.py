import random

from cart import Cart
from product import Product
from product_manager import ProductManager

manager = ProductManager()

manager.add_product(Product("Laptop", 95000, 5))
manager.add_product(Product("Wireless Mouse", 1500, 50))
manager.add_product(Product("Mechanical Keyboard", 4500, 25))
manager.add_product(Product("Monitor", 28000, 8))
manager.add_product(Product("Headphones", 6000, 15))

cart = Cart()
for product in random.sample(manager.products, 3):
    cart.add_product(product)

print("Cart contents:")
cart.display_cart()
print(f"Total to pay: {cart.total_price():.2f} RSD")
