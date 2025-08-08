class Person:
    name = "anonymous"

    # method 1: changing class attribute name
    # def change_name(self, name):
    #     self.__class__.name = name

    # method 2: changing class attribute using class method
    @classmethod
    def change_name(cls, name):
        cls.name = name


p1 = Person()
p1.change_name('Sohail Khan')
print(p1.name)
