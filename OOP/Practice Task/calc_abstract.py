from abc import ABC,abstractmethod

class Shape(ABC):
    def area(self):
        pass

class Rectangle(Shape):

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

class Circle(Shape):
    
    def __init__(self,radius):
        self.radius=radius

    def area(self):
        return 3.14*self.radius*self.radius

class Square(Shape):
    
    def __init__(self,side):
        self.side=side

    def area(self):
        return self.side*self.side
        
rec = Rectangle(10, 5)
cir = Circle(5)
squr = Square(6)

print("Rectangle Area:", rec.area())
print("Circle Area:", cir.area())
print("Square Area:", squr.area())
