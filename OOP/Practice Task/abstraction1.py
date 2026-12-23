from abc import ABC, abstractmethod

class Animal(ABC):
    
    @abstractmethod
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        print("Dog barks")
        
class Cat(Animal):
    def sound(self):
        print("Cat Meows")
        

dog=Dog()
cat=Cat()
animal=Animal()

animal.sound()
dog.sound()
cat.sound()