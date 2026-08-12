class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def display_info(self):
        print(f"Product: {self.name}, Price: ${self.price}")

if __name__ == "__main__":
    p = Product("Sample Product", 99.99)
    p.display_info()
