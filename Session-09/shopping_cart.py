class ShoppingCart:
    def __init__(self):
        self.products = []

    def add_item(self, new_product):
        self.products.append(new_product)

    def calculate_total(self):
        total_price = 0
        for product in self.products:
            total_price += product["price"]
        return total_price


my_cart = ShoppingCart()

my_cart.add_item({"name": "Laptop", "price": 50000})
my_cart.add_item({"name": "Mouse", "price": 1500})
my_cart.add_item({"name": "Keyboard", "price": 3000})

print("Shopping Cart:", my_cart.products)
print("Total Price:", my_cart.calculate_total())
