class vehicle:
    def display_info(self):
        print("this is a vehicle ")
class car(vehicle):
            def display_info(self):
                print("this is a car")
class bike(vehicle):
                    def display_info(self):
                        print("this is a bike")
v = vehicle()
c = car()
b = bike()
v.display_info()
c.display_info()
b.display_info()