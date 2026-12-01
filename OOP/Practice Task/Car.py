class Vehicle:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model

    def show_details(self):
        print("=====Vehicle Information=====")
        print("Brand :",self.brand)
        print("Model :",self.model)

class Car(Vehicle):
    def __init__(self, brand, model,number_of_doors):
        super().__init__(brand, model)
        self.number_of_doors=number_of_doors
        
    def show_car_details(self):
        self.show_details()
        print("Number of Doors:",self.number_of_doors)
        
class Bike(Vehicle):
    def __init__(self, brand, model,engine_cc):
        super().__init__(brand, model)
        self.engine_cc=engine_cc
        
    def show_bike_details(self):
        self.show_details()
        print("Engine in CC:",self.engine_cc)
        

car1=Car("Toyota","Glanza",4)
bike1=Bike("Royal Enfield","Classic 350","350 cc")

car1.show_car_details()
print()
bike1.show_bike_details()