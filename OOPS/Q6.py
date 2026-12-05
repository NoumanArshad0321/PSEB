class Temprature:

    def __init__(self, celsius):
        self.__celsius = celsius

    def get_celsius(self):
        return self.__celsius

    def set_celsius(self, celsius):
        self.__celsius = celsius

    def to_fahrenheit(self):

        if self.__celsius < -273.15:
            raise ValueError("Temperature cannot be below absolute zero (-273.15°C).")
        
        return (self.__celsius * 9/5) + 32

    def show(self):
        print(f"Temperature: {self.__celsius}°C, Fahrenheit: {self.to_fahrenheit()}°F")



temperature1 = Temprature(-273.15)
temperature1.show()

