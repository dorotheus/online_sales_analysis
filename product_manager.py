class ProductManager:
    """Manages the list of all available products."""

    def __init__(self):
        self.products = []

    def add_product(self, product):
        """Add a product to the list of available products."""
        self.products.append(product)

    def display_products(self):
        """Print information about all products."""
        if not self.products:
            print("No products available.")
            return
        for product in self.products:
            product.display_info()

    def total_inventory_value(self):
        """Return the total value of all products in stock."""
        return sum(product.total_value() for product in self.products)
