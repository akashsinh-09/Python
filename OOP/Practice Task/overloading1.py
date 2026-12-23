class Calculator:
    def add(self, a, b,*args):
        total=a+b

        for num in args:
            total+=num
            
        return total

calc = Calculator()
print(calc.add(10, 20))
print(calc.add(10,20,30,40))