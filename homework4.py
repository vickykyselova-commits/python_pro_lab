class Product:
    def __init__(self, title, price, quantity=0):
        self.title = title
        self.price = price
        self.quantity = quantity 
    def is_available(self):
        return self.quantity > 0

    def __str__(self):
        status = "в наявності" if self.is_available() else "немає в наявності"
        return f"{self.title} - {self.price} грн ({status}, залишок: {self.quantity})"


class Cart:
    def __init__(self, owner="Покупець"):
        self.owner = owner
        self.items = [] 

    def add_product(self, *args):
        for product in args:
            if product.is_available():
                self.items.append(product)
                product.quantity -= 1
                print(f"Додано: {product.title}")
            else:
                print(f"Товару '{product.title}' немає в наявності")

    def remove_product(self, product):
        if product in self.items:
            self.items.remove(product)
            product.quantity += 1 
            print(f"Видалено: {product.title}")
        else:
            print(f"Товару '{product.title}' немає в кошику")

    def total_price(self):
        total = 0
        for product in self.items:
            total += product.price
        return total

    def clear(self):
        for product in self.items:
            product.quantity += 1
        self.items = []
        print("Кошик очищено")

    def print_cart(self):
        if self.items != []:
            print(f"Кошик користувача {self.owner}:")
            for product in self.items:
                print(f"  {product.title} - {product.price} грн")
            print(f"Загальна вартість: {self.total_price()} грн")
        else:
            print(f"Кошик користувача {self.owner} порожній.")

pizza= Product("піца", 110, 2)
marmalade = Product("Мармелад", 50, 3)
apple = Product("яблуко", 10, 0) 

cart = Cart("Vika")

cart.add_product(pizza, marmalade,apple)
cart.print_cart()

print()
cart.remove_product(marmalade)
cart.print_cart()
print()
print(pizza)
print(marmalade)
print(apple)
print()
cart.clear()
cart.print_cart()