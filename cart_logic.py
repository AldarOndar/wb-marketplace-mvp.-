"""Упрощенная логика корзины учебного маркетплейса."""

class Cart:
    def __init__(self):
        self.items = {}  # product_id -> {name, price, quantity}

    def add(self, product_id, name, price, quantity=1):
        if quantity <= 0 or price < 0:
            raise ValueError("Количество должно быть положительным, цена — неотрицательной")
        if product_id in self.items:
            self.items[product_id]["quantity"] += quantity
        else:
            self.items[product_id] = {"name": name, "price": price, "quantity": quantity}

    def remove(self, product_id):
        self.items.pop(product_id, None)

    def total(self):
        return sum(x["price"] * x["quantity"] for x in self.items.values())

if __name__ == "__main__":
    cart = Cart()
    cart.add(1, "Рюкзак городской", 2490)
    cart.add(2, "Бутылка для воды", 690, quantity=2)
    print("Итого:", cart.total())
