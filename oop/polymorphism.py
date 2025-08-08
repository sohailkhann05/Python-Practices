class Complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def show_number(self):
        print(self.real, "i +", self.img,"j")

    def __add__(self, num2):
        newReal = self.real + num2.real
        newImg = self.img + num2.img
        return Complex(newReal, newImg)
    
num1 = Complex(1, 3)
num1.show_number()

num2 = Complex(4, 6)
num2.show_number()

# method 1
# num3 = num1.add(num2)
# num3.show_number()

# instead of using method 1 we want to directly use below
# num3 = num1 + num2
# num3.show_number() # will give error because we are returning Complex() and have not used dunder function
# dunder means that currently its add() we will make it to __add__

num3 = num1 + num2
num3.show_number()