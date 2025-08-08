# class blue print
class Car:
    def __init__(self):
        pass
    brand = "Vitz"
    color = "Off white"

    @staticmethod # decorator
    def hello():
        print('Hello')

# object instance of the class
obj = Car()
print(obj.brand)
print(obj.color)