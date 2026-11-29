class Product:
    def __init__(self,product_name,price):
        self.product_name=product_name
        self.price=price

    def product_info(self):
        print("=====Product Info=====")
        print("Product Name:",self.product_name)
        print("Price       :",self.price)
        
class Electronics(Product):
    def __init__(self, product_name, price,warranty):
        super().__init__(product_name, price)
        self.warranty=warranty
        
    def electronic_info(self):
        self.product_info()
        print("Warranty:",self.warranty)
        
class Mobile(Electronics):
    def __init__(self, product_name, price, warranty,ram,storage):
        super().__init__(product_name, price, warranty)
        self.ram=ram
        self.storage=storage

    def mobile_info(self):
        self.electronic_info()
        print("Ram    :",self.ram)
        print("Storage:",self.storage)
    
m1=Mobile("Samsung s23",75000,"2 years","12 GB","512 GB")

m1.mobile_info()