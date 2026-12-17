class Order:
    MAX_QUANTITY = 10

    def __init__(self, customer, item, quantity, price):
        self.customer = customer
        self.item = item
        self.quantity = quantity
        self.price = price

    def total(self):
        return self.quantity * self.price

    def can_order(self):
        return 1 <= self.quantity <= self.MAX_QUANTITY

    def __str__(self):
        return (
            f"Order for {self.customer}: {self.quantity} x {self.item} "
            f"(${self.total():.2f})"
        )

    def to_dict(self):
        return {
            "customer": self.customer,
            "item": self.item,
            "quantity": self.quantity,
            "price": self.price,
        }


def filter_orders_by_item(orders, item):
    return [order for order in orders if order.item == item]


orders = [
    Order("Avery", "Notebook", 2, 4.50),
    Order("Jordan", "Pen", 5, 1.25),
    Order("Morgan", "Notebook", 1, 4.50),
]

for order in orders:
    print(f"{order} | Dictionary: {order.to_dict()}")

valid_order = Order("Casey", "Pencil", 3, 0.75)
invalid_order = Order("Riley", "Pencil", 11, 0.75)
print(f"Valid quantity ({valid_order.quantity}): {valid_order.can_order()}")
print(f"Invalid quantity ({invalid_order.quantity}): {invalid_order.can_order()}")

notebook_orders = filter_orders_by_item(orders, "Notebook")
print(f"Notebook orders: {[order.to_dict() for order in notebook_orders]}")
