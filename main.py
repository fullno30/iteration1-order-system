class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class OrderItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity
    def subtotal(self):
        return self.product.price * self.quantity

class Order:
    def __init__(self):
        self.items = []

    def add_item(self, order_item):
        self.items.append(order_item)

    def total(self):
        return sum(item.subtotal() for item in self.items)

# Create products
mug = Product("Mug", 12.50)
scarf = Product("Scarf", 25.00)

# Create order
order = Order()

# Add items
order.add_item(OrderItem(mug, 2))
order.add_item(OrderItem(scarf, 1))

# Print subtotals
for item in order.items:
    print(f"Item: {item.product.name}x{item.quantity} = ${item.subtotal():.2f}")

# Print total
print(f"Total = ${order.total():.2f}")
