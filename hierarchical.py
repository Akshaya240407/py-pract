class vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed
    def display_info(self):
        print("Brand : ",self.brand)
        print("Speed : ",self.speed)
class Car(vehicle):
    def display_info(self):
        print("Car Brand : ",self.brand)
        print("Maximum Speed : ",self.speed,"km/h")
class Bike(vehicle):
    def display_info(self):
        print("Bike Brand : ", self.brand)
        print("Maximum Speed",self.speed,"km/h")
car = Car("Hyundai",180)
bike = Bike("yamaha",140)
car.display_info()
bike.display_info()