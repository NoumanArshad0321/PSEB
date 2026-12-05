class Employee:
    def __init__(self, name, basic_salary):
        self.name = name
        self.basic_salary = basic_salary

    def salary(self):
        return self.basic_salary

    def display(self):
        print(f"Name: {self.name}, Basic Salary: {self.basic_salary}, Salary: {self.salary}")


class Manager(Employee):
    def __init__(self, name, basic_salary, bonus):
        super().__init__(name, basic_salary)
        self.bonus = bonus

    def salary(self):
        return self.basic_salary + self.bonus

    def display(self):
        super().display()
        print(f"Bonus: {self.bonus}")



employee1 = Employee("John", 50000)
manager1 = Manager("Alice", 70000, 10000)


employee1.display()
manager1.display()
