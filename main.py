from product import Product
from product_manager import ProductManager

manager = ProductManager()

manager.add_product(Product("Laptop", 95000, 5))
manager.add_product(Product("Wireless Mouse", 1500, 50))
manager.add_product(Product("Mechanical Keyboard", 4500, 25))
manager.add_product(Product("Monitor", 28000, 8))
manager.add_product(Product("Headphones", 6000, 15))
