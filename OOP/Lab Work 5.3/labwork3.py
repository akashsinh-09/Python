class Animal:
    def __init__(self,dog,cat):
        self.dog=dog
        self.cat=cat
        
    def animal_info(self):
        print("===Animal Info====")
        print("Dog:",self.dog)
        print("Cat:",self.cat)

class Dog(Animal):
    def __init__(self, dog, cat,bark):
        super().__init__(dog, cat)
        self.bark=bark

    def dog_sound(self):
        self.animal_info()
        print("Dog sound:",self.bark)

class Cat(Animal):
    def __init__(self, dog, cat,sound):
        super().__init__(dog, cat)
        self.sound=sound

    def cat_sound(self):
        self.animal_info()
        print("Cat Sound:",self.sound)
        
d1=Dog("Huskey","Mini","Bark")
c1=Cat("Huskey","Mini","Meow")

d1.dog_sound()
print()
c1.cat_sound()