class ShoppingCart:
    def __init__(self, product_name, quantity, price):
        self.product_name = product_name
        self.quantity = quantity
        self.price = price

    def total_price(self):
        return self.quantity * self.price

    def display(self):
        print("Product Name :", self.product_name)
        print("Quantity     :", self.quantity)
        print("Price        :", self.price)
        print("Total Price  :", self.total_price())


cart = ShoppingCart("Laptop", 2, 45000)

cart.display()