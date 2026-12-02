class Vehicle:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model

    def vehicle_info(self):
        print("=====Vehicle Info=====")
        print("Brand :",self.brand)
        print("Model :",self.model)

class Car(Vehicle):
    def __init__(self, brand, model,fuel_type):
        super().__init__(brand, model)
        self.fuel_type=fuel_type
        
    def car_info(self):
        self.vehicle_info()
        print("Fuel Type:",self.fuel_type)
        
class Bike(Vehicle):
    def __init__(self, brand, model,engine_cc):
        super().__init__(brand, model)
        self.engine_cc=engine_cc
        
    def bike_info(self):
        self.vehicle_info()
        print("Engine CC:",self.engine_cc)
        
car1=Car("Toyota","Glanza","CNG")
bike1=Bike("Royal Enfield","Classic 350",350)

car1.car_info()
print()
bike1.bike_info()