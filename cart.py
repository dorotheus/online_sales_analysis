class Cart:
    """Shopping cart of a customer."""

    def __init__(self):
        self.cart_items = []

    def add_product(self, product):
        """Add a product to the cart."""
        self.cart_items.append(product)

    def total_price(self):
        """Return the amount to pay for all products in the cart."""
        return sum(product.price for product in self.cart_items)

    def display_cart(self):
        """Print the contents of the cart."""
        if not self.cart_items:
            print("The cart is empty.")
            return
        for product in self.cart_items:
            print(f"- {product.name}: {product.price:.2f} RSD")
