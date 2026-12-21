class Product:
    """A product in the online store."""

    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_info(self):
        """Print information about the product."""
        print(f"Product: {self.name} | Price: {self.price:.2f} RSD | Quantity: {self.quantity}")

    def update_quantity(self, new_quantity):
        """Set a new quantity for the product (must not be negative)."""
        if new_quantity < 0:
            raise ValueError("Quantity cannot be negative.")
        self.quantity = new_quantity

    def total_value(self):
        """Return the value of the stock for this product (price * quantity)."""
        return self.price * self.quantity
