class vehicle:
    def __init__(self,brand):
        self.brand=brand
class car(vehicle):
    def __init__(self, brand,model):
        super().__init__(brand)
        self.model=model
    def display_info(self):
        print("Brand:",self.brand)
        print("model:",self.model)
car=car("toyota","innova")
car.display_info()