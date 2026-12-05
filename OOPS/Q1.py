class Mobile:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def show(self):
        print(f"{self.brand} {self.model} :Rs . {self.price}")    





mobile1 = Mobile("Samsung", "Galaxy S21", 79999)
mobile2 = Mobile("Apple", "iPhone 13", 99999)
mobile3 = Mobile("OnePlus", "9 Pro", 64999)

mobile1.show()
mobile2.show()
mobile3.show()