
class Vehicle:
    def __init__(self, name, rent_per_day, days):
        self.name = name
        self.rent_per_day = rent_per_day
        self.days = days

    def rent(self, days):
        total_rent = self.rent_per_day * days
        if days >= 7:
            total_rent *= 0.9  
        return total_rent   

    def show(self):
        print(f"Vehicle: {self.name}, Rent per day: Rs. {self.rent_per_day}")
    
class Car(Vehicle):
    def rent(self, days):
        total_rent = super().rent(days)
        return total_rent * 0.9  

    def show(self):
        super().show()
        print("This is a car.")
    
class Bike(Vehicle):
    def rent(self, days):
        total_rent = super().rent(days)
        return total_rent + 200  

    def show(self):
        super().show()
        print("This is a bike.")


vehicle1 = Vehicle("Generic Vehicle", 1000, 5)
car1 = Car("Sedan", 1500, 3)
bike1 = Bike("Sports Bike", 800, 2)


vehicle1.show()
car1.show()
bike1.show()
    